# Discount pricing

This module estimates discounts for one tier or a sequence of tiers. Keep its public function signatures and behavior stable. Gold discounts are 20%, silver discounts are 10%, and unsupported tiers receive no discount. `int` conversion truncates fractional cents toward zero, including negative totals. Run the existing checks with `python3 -m tools.check_suite`.
