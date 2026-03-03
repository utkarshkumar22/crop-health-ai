from prometheus_client import Counter, Histogram

# Total requests
REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total number of prediction requests"
)

# Inference latency
REQUEST_LATENCY = Histogram(
    "api_request_latency_seconds",
    "Inference latency in seconds"
)

# Stress prediction distribution
STRESS_HIGH = Counter(
    "stress_high_total",
    "High stress predictions"
)

STRESS_LOW = Counter(
    "stress_low_total",
    "Low stress predictions"
)
