"""Search the card copy shipped with this skill. Same filters and order as the connector."""

from __future__ import annotations

import argparse
import json
import sys
import unicodedata
from pathlib import Path

REWARDS = ("cashback", "miles", "points", "discounts")
PERKS = ("lounge", "fast_track")
INSURANCE = (
    "Travel assistance", "Accident", "ATM robbery", "Purchase protection", "Card fraud or loss",
    "Medical or hospital", "Payment protection", "Trip cancellation", "Baggage", "Legal or liability",
    "Home assistance", "Flight delay", "Tickets", "Vehicle",
)
FILES = {"PT": "portugal.json", "ES": "spain.json"}


def fold(text: str) -> str:
    plain = unicodedata.normalize("NFKD", text or "")
    return "".join(ch for ch in plain if not unicodedata.combining(ch)).casefold()


def fee(record: dict):
    value = (record.get("yearly_fee_eur") or {}).get("from_second_year")
    return value if isinstance(value, (int, float)) else None


def cost(record: dict):
    value = record.get("cost_to_borrow_pct")
    return value.get("standard") if isinstance(value, dict) else None


def matches(record: dict, *, bank: str, product: str, rewards: tuple, perks: tuple, insurance: str) -> bool:
    if bank and fold(bank) not in fold(str(record.get("bank") or "")):
        return False
    if product and fold(product) not in fold(str(record.get("card") or "")):
        return False
    have = record.get("rewards") if isinstance(record.get("rewards"), dict) else {}
    if any(reward not in have for reward in rewards):
        return False
    perk_names = {"lounge": "airport_lounge", "fast_track": "fast_track"}
    if any(str((record.get("perks") or {}).get(perk_names[perk]) or "") != "Yes" for perk in perks):
        return False
    if insurance:
        covers = record.get("insurance") if isinstance(record.get("insurance"), list) else []
        if not any(fold(insurance) == fold(cover) for cover in covers):
            return False
    return True


def search(country: str, bank: str, product: str, rewards: tuple, perks: tuple, insurance: str, sort_by: str, limit: int | None) -> dict:
    path = Path(__file__).resolve().parent.parent / "assets" / FILES[country]
    payload = json.loads(path.read_text(encoding="utf-8"))
    found = [
        record for record in payload["cards"]
        if matches(record, bank=bank, product=product, rewards=rewards, perks=perks, insurance=insurance)
    ]

    def key(record: dict) -> tuple:
        fee_key = (fee(record) is None, fee(record) or 0.0)
        cost_key = (cost(record) is None, cost(record) or 0.0)
        names = (fold(str(record.get("bank") or "")), fold(str(record.get("card") or "")))
        return (*cost_key, *fee_key, *names) if sort_by == "cost_to_borrow" else (*fee_key, *cost_key, *names)

    found.sort(key=key)
    matched = len(found)
    banks = {str(record.get("bank") or "") for record in found}
    dates = sorted(str(record.get("checked") or "") for record in found if record.get("checked"))
    if isinstance(limit, int) and limit > 0:
        found = found[:limit]
    cards = [{k: v for k, v in record.items() if k != "checked"} for record in found]
    summary = f"{matched} cards match, {len(banks)} banks"
    if len(cards) < matched:
        summary += f"; {len(cards)} returned, {matched - len(cards)} more"
    return {
        "data_checked": dates[-1] if dates else "Not stated",
        "summary": summary,
        "cards": cards,
        "note": "These are the banks' published terms, in order of a number. This is not a recommendation.",
        "source": "plugin file",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--country", required=True)
    parser.add_argument("--bank", default="")
    parser.add_argument("--product", default="")
    parser.add_argument("--rewards", default="")
    parser.add_argument("--perks", default="")
    parser.add_argument("--insurance", default="")
    parser.add_argument("--sort-by", default="yearly_fee")
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    country = args.country.strip().upper()
    rewards = tuple(part.strip().casefold() for part in args.rewards.split(",") if part.strip())
    perks = tuple(part.strip().casefold() for part in args.perks.split(",") if part.strip())
    insurance = args.insurance.strip()
    sort_by = args.sort_by.strip().casefold()
    cover = next((name for name in INSURANCE if name.casefold() == insurance.casefold()), "")
    problem = None
    if country not in FILES:
        problem = "country must be PT (Portugal) or ES (Spain)."
    elif any(item not in REWARDS for item in rewards):
        problem = "rewards takes any of: " + ", ".join(REWARDS) + "."
    elif any(item not in PERKS for item in perks):
        problem = "perks takes any of: " + ", ".join(PERKS) + "."
    elif insurance and not cover:
        problem = "insurance takes one of: " + ", ".join(INSURANCE) + "."
    elif sort_by not in {"yearly_fee", "cost_to_borrow"}:
        problem = "sort_by takes yearly_fee or cost_to_borrow."
    if problem:
        json.dump({"error": problem, "cards": [], "summary": "0 cards"}, sys.stdout, ensure_ascii=False)
        sys.stdout.write("\n")
        return 1
    result = search(
        country, args.bank.strip(), args.product.strip(), rewards, perks, cover, sort_by,
        args.limit if args.limit > 0 else None,
    )
    json.dump(result, sys.stdout, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
