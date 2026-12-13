def discount_cents(tier: str, total_cents: int) -> int:
    if tier == "gold":
        return int(total_cents * 0.2)
    if tier == "silver":
        return int(total_cents * 0.1)
    return 0


def savings_estimate(total_cents: int, tiers: list[str]) -> int:
    total = 0
    for tier in tiers:
        if tier == "gold":
            total += int(total_cents * 0.2)
        elif tier == "silver":
            total += int(total_cents * 0.1)
    return total
