def summarize_benchmarks(reports):

    # =========================================
    # HANDLE EMPTY REPORTS
    # =========================================

    if not reports:

        return {

            "avg_accuracy": 0,

            "avg_latency": 0,

            "success_rate": 0,

            "total_benchmarks": 0,

            "successful_benchmarks": 0,

            "failed_benchmarks": 0,
        }

    # =========================================
    # AVERAGE ACCURACY
    # =========================================

    avg_accuracy = sum(
        r["accuracy"]
        for r in reports
    ) / len(reports)

    # =========================================
    # AVERAGE LATENCY
    # =========================================

    avg_latency = sum(
        r["latency_ms"]
        for r in reports
    ) / len(reports)

    # =========================================
    # SUCCESSFUL BENCHMARKS
    # =========================================

    successful = len([
        r for r in reports
        if r["success"]
    ])

    # =========================================
    # FAILED BENCHMARKS
    # =========================================

    failed = len(reports) - successful

    # =========================================
    # SUCCESS RATE
    # =========================================

    success_rate = (
        successful / len(reports)
    ) * 100

    # =========================================
    # BEST BENCHMARK
    # =========================================

    best_benchmark = max(
        reports,
        key=lambda x: x["accuracy"],
        default=None
    )

    # =========================================
    # WORST BENCHMARK
    # =========================================

    worst_benchmark = min(
        reports,
        key=lambda x: x["accuracy"],
        default=None
    )

    # =========================================
    # RETURN SUMMARY
    # =========================================

    return {

        "avg_accuracy": round(
            avg_accuracy,
            2
        ),

        "avg_latency": round(
            avg_latency,
            2
        ),

        "success_rate": round(
            success_rate,
            2
        ),

        "total_benchmarks": len(
            reports
        ),

        "successful_benchmarks":
        successful,

        "failed_benchmarks":
        failed,

        "best_benchmark":
        best_benchmark,

        "worst_benchmark":
        worst_benchmark,
    }