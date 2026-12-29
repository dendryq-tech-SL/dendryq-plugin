---
name: credit-cards
description: Answers questions about credit cards sold in Portugal or Spain, including the yearly fee, the cost to borrow, rewards, perks or insurance. Use when someone asks about credit cards in Portugal or Spain, cartões de crédito, tarjetas de crédito, anuidade, cuota anual, TAN, TIN, TAEG, TAE, cashback, miles, milhas, millas, a revolving card, or a card that is paid in full each month.
---

Answer from the dendryq connector. Use its `search_credit_cards` tool.

1. If the country is not clear, ask whether they mean Portugal or Spain. Do not search until the country is known. The tool defaults to Portugal.
2. When someone asks which card to get, ask up to 2 short questions in one message: which bank they use, and what matters most (no fee, borrowing, or a reward). Skip any question they already answered. Then search.
3. Call it with `country` PT for Portugal or ES for Spain; one call is one country. Pass `bank`, `product`, `rewards`, `perks` or `insurance` only when the person asked for them. Use `sort_by` `yearly_fee` unless they ask about the cost to borrow; then use `cost_to_borrow`. Use `limit` 5 for a short list. Omit `limit` for a complete list, and when the question needs a detail the tool cannot filter, such as cashback at petrol stations or who can get the card: read every match, then keep the cards that fit.
4. Show a short table: Card (bank and card name, linked with `link`), Who can get it, Yearly fee (and the way to pay less), Cost to borrow €1,500 over 12 months, Rewards. Show up to 5 cards; when they ask for a complete list, show every card or say how many more there are.
5. Keep each card's `link` on its name. Do not replace it: it opens the bank's page.
6. When `if_fee_waived` equals `standard`, say the cost once.
7. Do not say which card or bank is best. A fact that orders cards by a number, such as the lowest yearly fee, is fine.
8. Say the fees, rewards and other published terms are the banks' figures on `data_checked`. The cost to borrow is dendryq's calculation on the same €1,500 over 12 months example, not the bank's printed yearly cost. The bank confirms what applies to the person. dendryq does not approve credit and does not take applications.

A missing figure stays missing. For the fields, read the presentation file in the references folder of this skill.
