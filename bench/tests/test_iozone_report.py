import pytest

from iozone_report import IozoneReportError, aggregate_runs, parse_report

SAMPLE_OUTPUT = """\
        Iozone: Performance Test of File I/O
        Auto Mode
        O_DIRECT feature enabled

Excel output is below:

"Writer report"
        "64"  "1024"
"65536"   1000   2000
"131072"   1100   2100

"Re-writer report"
        "64"  "1024"
"65536"   1500   2500
"131072"   1600   2600

"Random read report"
        "64"  "1024"
"65536"   300   900
"131072"   310   910

iozone test complete.
"""


def test_parses_every_report_section_into_throughput_samples():
    samples = parse_report(SAMPLE_OUTPUT)

    assert set(samples) == {"Writer", "Re-writer", "Random read"}
    assert samples["Writer"][(65536, 1024)] == 2000
    assert samples["Random read"][(131072, 64)] == 310


def test_ignores_text_outside_report_sections():
    samples = parse_report(SAMPLE_OUTPUT)

    assert all(len(cells) == 4 for cells in samples.values())


def test_rejects_row_with_more_values_than_record_sizes():
    malformed = '"Writer report"\n        "64"\n"65536"   1000   2000\n'

    with pytest.raises(IozoneReportError, match="65536"):
        parse_report(malformed)


def test_rejects_output_without_any_report():
    with pytest.raises(IozoneReportError):
        parse_report("iozone test complete.\n")


def test_aggregates_runs_into_mean_and_standard_deviation():
    runs = [
        {"Writer": {(65536, 64): 1000.0}},
        {"Writer": {(65536, 64): 2000.0}},
        {"Writer": {(65536, 64): 3000.0}},
    ]

    stats = aggregate_runs(runs)

    assert stats["Writer"][(65536, 64)].mean == pytest.approx(2000.0)
    assert stats["Writer"][(65536, 64)].stdev == pytest.approx(1000.0)
    assert stats["Writer"][(65536, 64)].runs == 3


def test_single_run_has_zero_standard_deviation():
    stats = aggregate_runs([{"Writer": {(65536, 64): 1000.0}}])

    assert stats["Writer"][(65536, 64)].stdev == 0.0
