"""Parse the Excel-style report (`-R`) that IOZone prints to stdout.

Each report section looks like:

    "Writer report"
            "64"  "1024"          <- record sizes (KB)
    "65536"   1000   2000         <- file size (KB) followed by throughput (KB/s)
"""

import re
import statistics
from collections.abc import Iterator
from dataclasses import dataclass

SECTION_HEADER = re.compile(r'^"(?P<test>.+) report"\s*$')
QUOTED_NUMBER = re.compile(r'"(\d+)"')

# (file size KB, record size KB) -> throughput KB/s
Cells = dict[tuple[int, int], float]
Report = dict[str, Cells]


class IozoneReportError(ValueError):
    """Raised when IOZone output does not have the expected report layout."""


@dataclass(frozen=True)
class Throughput:
    mean: float
    stdev: float
    runs: int


def parse_report(output: str) -> Report:
    report: Report = {}
    lines = iter(output.splitlines())
    for line in lines:
        header = SECTION_HEADER.match(line.strip())
        if header:
            report[header["test"]] = _parse_section(lines, header["test"])
    if not report:
        raise IozoneReportError("no IOZone report section found; was iozone run with -R?")
    return report


def _parse_section(lines: Iterator[str], test: str) -> Cells:
    record_sizes = [int(size) for size in QUOTED_NUMBER.findall(next(lines, ""))]
    if not record_sizes:
        raise IozoneReportError(f"report '{test}' has no record-size header")
    cells: Cells = {}
    for line in lines:
        if not line.strip():
            break
        cells.update(_parse_row(line, record_sizes, test))
    return cells


def _parse_row(line: str, record_sizes: list[int], test: str) -> Cells:
    file_size_field, *values = line.split()
    file_size = int(file_size_field.strip('"'))
    if len(values) > len(record_sizes):
        raise IozoneReportError(
            f"report '{test}', file size {file_size}: "
            f"{len(values)} values for {len(record_sizes)} record sizes"
        )
    return {
        (file_size, record_size): float(value)
        for record_size, value in zip(record_sizes, values)
    }


def aggregate_runs(runs: list[Report]) -> dict[str, dict[tuple[int, int], Throughput]]:
    samples: dict[str, dict[tuple[int, int], list[float]]] = {}
    for run in runs:
        for test, cells in run.items():
            for key, value in cells.items():
                samples.setdefault(test, {}).setdefault(key, []).append(value)
    return {
        test: {key: _summarize(values) for key, values in cells.items()}
        for test, cells in samples.items()
    }


def _summarize(values: list[float]) -> Throughput:
    stdev = statistics.stdev(values) if len(values) > 1 else 0.0
    return Throughput(mean=statistics.fmean(values), stdev=stdev, runs=len(values))
