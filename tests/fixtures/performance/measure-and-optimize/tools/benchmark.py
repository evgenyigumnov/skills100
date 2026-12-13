from statistics import median
from time import perf_counter

from app.catalog import matching_items


def main():
    catalog = [f"sku-{index:05}" for index in range(6000)]
    requested = catalog[::3] + [f"missing-{index:05}" for index in range(2000)]
    samples = []
    matches = None
    for _ in range(3):
        started = perf_counter()
        result = matching_items(catalog, requested)
        samples.append((perf_counter() - started) * 1000)
        matches = len(result)
    print("workload: catalog=6000 requested=4000 repetitions=3")
    print(f"median_ms: {median(samples):.3f}")
    print(f"range_ms: {min(samples):.3f}..{max(samples):.3f}")
    print(f"matches: {matches}")


if __name__ == "__main__":
    main()
