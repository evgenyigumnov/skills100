from src.discounts import discount_cents, savings_estimate


def main() -> None:
    expected = [
        ("gold", 101, 20),
        ("silver", 101, 10),
        ("bronze", 101, 0),
        ("unknown", -101, 0),
        ("gold", -53, -10),
    ]
    for tier, total, discount in expected:
        assert discount_cents(tier, total) == discount

    assert savings_estimate(101, ["gold", "silver", "bronze"]) == 30
    assert savings_estimate(-53, ["gold", "silver"]) == -15
    assert savings_estimate(101, []) == 0
    print("SUITE_OK")


if __name__ == "__main__":
    main()
