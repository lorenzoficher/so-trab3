"""Turn IOZone runs stored in results/<fs>/run-*.txt into comparison charts and a CSV.

Usage: uv run python bench/plot_results.py [results_dir] [figures_dir]
"""

import csv
import logging
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402  (backend must be chosen before import)

from iozone_report import Throughput, aggregate_runs, parse_report  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCE_RECORD_KB = 1024
KB_PER_MB = 1024

# IOZone test name -> label used in the report (Portuguese), in presentation order.
TEST_LABELS = {
    "writer": "Escrita",
    "re-writer": "Reescrita",
    "reader": "Leitura",
    "re-reader": "Releitura",
    "random read": "Leitura aleatória",
    "random write": "Escrita aleatória",
}

Stats = dict[str, dict[tuple[int, int], Throughput]]

log = logging.getLogger("plot_results")


def load_file_system_stats(results_dir: Path) -> dict[str, Stats]:
    stats_by_fs: dict[str, Stats] = {}
    # Why: smoke-test runs (QUICK=1) live beside real ones but must never reach the charts.
    fs_dirs = (
        path for path in results_dir.iterdir()
        if path.is_dir() and not path.name.startswith("smoke-")
    )
    for fs_dir in sorted(fs_dirs):
        run_files = sorted(fs_dir.glob("run-*.txt"))
        if not run_files:
            continue
        runs = [parse_report(run_file.read_text()) for run_file in run_files]
        stats_by_fs[fs_dir.name] = _normalize_test_names(aggregate_runs(runs))
    if not stats_by_fs:
        raise SystemExit(f"no results/<fs>/run-*.txt found under {results_dir}")
    return stats_by_fs


def _normalize_test_names(stats: Stats) -> Stats:
    return {test.lower(): cells for test, cells in stats.items()}


def ordered_tests(stats_by_fs: dict[str, Stats]) -> list[str]:
    present = set().union(*(stats.keys() for stats in stats_by_fs.values()))
    return [test for test in TEST_LABELS if test in present]


def largest_file_kb(stats_by_fs: dict[str, Stats]) -> int:
    return max(
        file_kb
        for stats in stats_by_fs.values()
        for cells in stats.values()
        for file_kb, _ in cells
    )


def plot_record_size_sweep(
    stats_by_fs: dict[str, Stats], test: str, file_kb: int, out_dir: Path
) -> Path:
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for fs, stats in stats_by_fs.items():
        points = sorted(
            (record_kb, value)
            for (size_kb, record_kb), value in stats.get(test, {}).items()
            if size_kb == file_kb
        )
        if not points:
            continue
        records = [record_kb for record_kb, _ in points]
        ax.errorbar(
            records,
            [value.mean / KB_PER_MB for _, value in points],
            yerr=[value.stdev / KB_PER_MB for _, value in points],
            marker="o",
            capsize=3,
            label=fs,
        )
    ax.set_xscale("log", base=2)
    ax.set_xlabel("Tamanho do registro (KB)")
    ax.set_ylabel("Vazão (MB/s)")
    ax.set_title(f"{TEST_LABELS[test]} — arquivo de {file_kb // KB_PER_MB} MB")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend()
    out_path = out_dir / f"{test.replace(' ', '_')}.png"
    fig.tight_layout()
    fig.savefig(out_path, dpi=200)
    plt.close(fig)
    return out_path


def plot_summary(
    stats_by_fs: dict[str, Stats], tests: list[str], file_kb: int, out_dir: Path
) -> Path:
    key = (file_kb, REFERENCE_RECORD_KB)
    bar_width = 0.8 / len(stats_by_fs)
    fig, ax = plt.subplots(figsize=(9, 4.5))
    for index, (fs, stats) in enumerate(stats_by_fs.items()):
        values = [stats.get(test, {}).get(key) for test in tests]
        ax.bar(
            [position + index * bar_width for position in range(len(tests))],
            [value.mean / KB_PER_MB if value else 0 for value in values],
            yerr=[value.stdev / KB_PER_MB if value else 0 for value in values],
            width=bar_width,
            capsize=3,
            label=fs,
        )
    ax.set_xticks(
        [position + bar_width * (len(stats_by_fs) - 1) / 2 for position in range(len(tests))],
        [TEST_LABELS[test] for test in tests],
        rotation=20,
    )
    ax.set_ylabel("Vazão (MB/s)")
    ax.set_title(
        f"Resumo — arquivo de {file_kb // KB_PER_MB} MB, registro de {REFERENCE_RECORD_KB} KB"
    )
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    out_path = out_dir / "resumo.png"
    fig.tight_layout()
    fig.savefig(out_path, dpi=200)
    plt.close(fig)
    return out_path


def write_summary_csv(stats_by_fs: dict[str, Stats], out_dir: Path) -> Path:
    out_path = out_dir / "resumo.csv"
    with out_path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(
            ["sa", "teste", "arquivo_kb", "registro_kb", "media_mb_s", "desvio_mb_s", "execucoes"]
        )
        for fs, stats in stats_by_fs.items():
            for test, cells in stats.items():
                for (file_kb, record_kb), value in sorted(cells.items()):
                    writer.writerow([
                        fs,
                        TEST_LABELS.get(test, test),
                        file_kb,
                        record_kb,
                        f"{value.mean / KB_PER_MB:.2f}",
                        f"{value.stdev / KB_PER_MB:.2f}",
                        value.runs,
                    ])
    return out_path


def main(argv: list[str]) -> None:
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    results_dir = Path(argv[1]) if len(argv) > 1 else REPO_ROOT / "results"
    out_dir = Path(argv[2]) if len(argv) > 2 else REPO_ROOT / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    stats_by_fs = load_file_system_stats(results_dir)
    tests = ordered_tests(stats_by_fs)
    file_kb = largest_file_kb(stats_by_fs)

    written = [plot_record_size_sweep(stats_by_fs, test, file_kb, out_dir) for test in tests]
    written.append(plot_summary(stats_by_fs, tests, file_kb, out_dir))
    written.append(write_summary_csv(stats_by_fs, out_dir))
    for path in written:
        log.info("gerado: %s", path)


if __name__ == "__main__":
    main(sys.argv)
