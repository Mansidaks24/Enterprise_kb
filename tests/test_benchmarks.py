import pytest

from app.benchmarking.benchmark_runner import (
    BenchmarkRunner
)

from app.benchmarking.benchmark_metrics import (
    summarize_benchmarks
)


@pytest.mark.asyncio
async def test_benchmark_runner():

    runner = BenchmarkRunner()

    reports = await runner.run_benchmarks()

    assert len(reports) > 0

    summary = summarize_benchmarks(
        reports
    )

    assert (
        summary["avg_accuracy"]
        >= 50
    )

    assert (
        summary["success_rate"]
        >= 50
    )