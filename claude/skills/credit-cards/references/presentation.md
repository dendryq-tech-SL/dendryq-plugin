# Credit-card connector fields

Every answer has `data_checked`, `summary`, `cards`, `guide` and `note`. The `guide` explains the fields; this file only lists them.

Each card has the same fields:

- `bank`, `card`, `country`, `link` (the card's page, through a dendryq link)
- `who_can_get_it`
- `ways_to_pay` (pay in full each month, revolving, split a purchase)
- `yearly_fee_eur` (`first_year`, `from_second_year`; before Portugal's 4% stamp duty)
- `ways_to_pay_less` (each `condition` with its `yearly_fee_eur`)
- `cost_to_borrow_pct` (`standard`, `if_fee_waived`), or a word such as Not offered. This is dendryq's calculation for €1,500 over 12 months, not the bank's printed yearly cost
- `rewards`: `cashback`, `points`, `miles`, `discounts`, each a list of lines with `rate`, `rate_pct` or `per_eur`, `where`, `limit` (`cap_eur`, `cap_period`), `condition`
- `welcome_offer`, `perks` (`airport_lounge`, `fast_track`), `insurance`

Arguments: `country`, `bank`, `product`, `rewards` (cashback, miles, points, discounts), `perks` (lounge, fast_track), `insurance`, `sort_by` (yearly_fee or cost_to_borrow), `limit`.
