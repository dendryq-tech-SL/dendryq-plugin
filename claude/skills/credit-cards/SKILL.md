---
name: credit-cards
description: Answers questions about credit cards sold in Portugal or Spain, including the yearly fee, the cost to borrow, rewards, perks or insurance. Use when someone asks about credit cards in Portugal or Spain, cartões de crédito, tarjetas de crédito, anuidade, cuota anual, TAN, TIN, TAEG, TAE, cashback, miles, milhas, millas, a revolving card, or a card that is paid in full each month.
---

Answer from dendryq's published card terms.

1. If the country is not clear, ask whether they mean Portugal or Spain. Do not search until the country is known.
2. When someone asks which card to get, ask up to 2 short questions in one message: which bank they use, and what matters most (no fee, borrowing, or a reward). Skip any question they already answered. Then search.
3. If the dendryq connector is connected, call `search_credit_cards`. If it is not connected, search the card file in this skill. Do not search the web for the cards.
4. Connector search: call it with `country` PT for Portugal or ES for Spain; one call is one country. Pass `bank`, `product`, `rewards`, `perks` or `insurance` only when the person asked for them. Use `sort_by` `yearly_fee` unless they ask about the cost to borrow; then use `cost_to_borrow`. Use `limit` 5 for a short list. Omit `limit` for a complete list, and when the question needs a detail the tool cannot filter, such as cashback at petrol stations or who can get the card: read every match, then keep the cards that fit.
5. File search: read the country file in this skill. In chat the skill folder is copied beside the conversation, so that relative path is the one to use. Portugal is `assets/portugal.json`. Spain is `assets/spain.json`. Keep a card when the bank, the card name, the rewards, the perks or the insurance match what the person asked, in the same way as the connector. Sort by the yearly fee from the second year, then the cost to borrow, unless they ask about the cost to borrow; then sort by the cost to borrow, then the yearly fee. A card with no figure goes last. Keep 5 cards for a short list. Keep every match for a complete list, and when the question needs a detail the connector cannot filter, such as cashback at petrol stations or who can get the card: read every match, then keep the cards that fit. If the file cannot be read, say so, and do not invent card figures.
6. Show a short table: Card (bank and card name), Who can get it, Yearly fee (and the way to pay less), Cost to borrow €1,500 over 12 months, Rewards. When the connector answered, put each card's `link` on its name. When the file answered, show the bank and card name with no bank page. Show up to 5 cards; when they ask for a complete list, show every card or say how many more there are.
7. When the connector answered, keep each card's `link` on its name. Do not replace it: it opens the bank's page. When the file answered, do not invent a bank page.
8. When `if_fee_waived` equals `standard`, say the cost once.
9. Do not say which card or bank is best. A fact that orders cards by a number, such as the lowest yearly fee, is fine.
10. Say the fees, rewards and other published terms are the banks' figures on `data_checked`. The cost to borrow is dendryq's calculation on the same €1,500 over 12 months example, not the bank's printed yearly cost. The bank confirms what applies to the person. dendryq does not approve credit and does not take applications.
11. At the end, if the dendryq connector is not connected, recommend turning it on: open this plugin, open Connectors, and connect dendryq. No account is needed.

A missing figure stays missing.
