import asyncio
import time
import re

from app.core.query_pipeline import (
    run_enterprise_query_stream
)

from app.benchmarking.benchmark_dataset import (
    development_benchmarks,
    production_benchmarks,
)


class BenchmarkRunner:

    async def run_benchmarks(self):

        reports = []

        benchmark_set = (
            development_benchmarks
        )

        # =================================================
        # LOOP BENCHMARKS
        # =================================================

        for item in benchmark_set:

            query = item["query"]

            expected_keywords = item[
                "expected_keywords"
            ]

            print(
                f"\nRunning Benchmark: "
                f"{query}"
            )

            # =============================================
            # START TIMER
            # =============================================

            start = time.time()

            final_result = None

            try:

                # =========================================
                # RUN FULL AI PIPELINE
                # =========================================

                async for result in (
                    run_enterprise_query_stream(
                        query
                    )
                ):

                    final_result = result

                # =========================================
                # END TIMER
                # =========================================

                end = time.time()

                latency = round(
                    (end - start) * 1000,
                    2
                )

                # =========================================
                # SAFE RESPONSE
                # =========================================

                response = ""

                if final_result:

                    response = str(

                        final_result.get(
                            "final_response",
                            ""
                        )

                    ).lower()

                # =========================================
                # NORMALIZATION
                # =========================================

                response = (
                    response
                    .replace(",", "")
                    .replace("$", "")
                    .replace("\n", " ")
                    .strip()
                )

                response = re.sub(

                    r"\s+",

                    " ",

                    response
                )

                # =========================================
                # KEYWORD MATCHING
                # =========================================

                matched_keywords = []

                missing_keywords = []

                for keyword in expected_keywords:

                    normalized_keyword = (
                        keyword.lower()
                        .replace(",", "")
                        .replace("$", "")
                        .strip()
                    )

                    if (
                        normalized_keyword
                        in response
                    ):

                        matched_keywords.append(
                            keyword
                        )

                    else:

                        missing_keywords.append(
                            keyword
                        )

                # =========================================
                # ACCURACY
                # =========================================

                total_keywords = len(
                    expected_keywords
                )

                if total_keywords == 0:

                    accuracy = 100

                else:

                    accuracy = (

                        len(matched_keywords)

                        / total_keywords

                    ) * 100

                # =========================================
                # SUCCESS
                # =========================================

                success = accuracy >= 50

                # =========================================
                # REPORT
                # =========================================

                reports.append({

                    "query": query,

                    "accuracy": round(
                        accuracy,
                        2
                    ),

                    "latency_ms": latency,

                    "matched_keywords":
                    matched_keywords,

                    "missing_keywords":
                    missing_keywords,

                    "success":
                    success,

                    "response":
                    response
                })

            # =============================================
            # ERROR HANDLING
            # =============================================

            except Exception as e:

                reports.append({

                    "query": query,

                    "accuracy": 0,

                    "latency_ms": 0,

                    "matched_keywords": [],

                    "missing_keywords":
                    expected_keywords,

                    "success": False,

                    "error": str(e)
                })

        return reports