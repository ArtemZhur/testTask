from prometheus_client import start_http_server, Counter, Histogram

# Counter for total tests run
TEST_COUNTER = Counter("pytest_tests_total", "Total pytest tests run")

# Histogram to track test durations
TEST_DURATION = Histogram(
    "pytest_test_duration_seconds",
    "Duration of pytest tests",
    buckets=(0.01, 0.05, 0.1, 0.25, 0.5, 1, 2, 5, 10)
)

def start_metrics():
    start_http_server(8000)
    print("✅ Metrics server running on port 8000")
