"""Compare two print quotes on the same merchandise brief."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

REQUESTS = [
    [
        "/v1/quote-comparisons",
        {
            "requirements": {
                "item": "Embroidered caps",
                "quantity": 80,
                "currency": "USD",
                "budgetCents": 150000
            },
            "first": {
                "shop": "Option A",
                "unitCents": 1500,
                "quotedQuantity": 80,
                "setupCents": 4000,
                "otherCents": 0
            },
            "second": {
                "shop": "Option B",
                "unitCents": 1450,
                "quotedQuantity": 80,
                "shippingCents": 12000,
                "setupCents": 6000,
                "otherCents": 0
            }
        }
    ]
]


def summarize(responses):
    pair, = responses
    quotes = [pair["first"], pair["second"]]
    totals = [q.get("deliveredCents") for q in quotes]
    delta = pair.get("secondMinusFirstCents")
    valid = (pair.get("comparable") is True
             and all(type(v) is int and v >= 0 for v in totals)
             and type(delta) is int and delta == totals[1] - totals[0])
    label = "unresolved"
    if valid:
        label = "tie" if delta == 0 else ("A" if delta > 0 else "B")
    return {
        "currency": pair["currency"],
        "changed_fields": [d["field"] for d in pair["changes"]],
        "questions": [[f["code"] for f in q["flags"]] for q in quotes],
        "lower_delivered_cost": label,
        "b_minus_a_cents": delta if valid else None,
    }


def fetch(path, body):
    """Call a fixed public planning route, without sending local files."""
    payload = None if body is None else json.dumps(body).encode("utf-8")
    headers = {"Accept": "application/json, text/event-stream",
               "User-Agent": "MerchPorter-Examples/1.0"}
    if body is not None:
        headers["Content-Type"] = "application/json"
    request = Request("https://merchporter.com" + path, data=payload, headers=headers)
    with urlopen(request, timeout=25) as response:
        return json.load(response)


def sample():
    return json.loads(Path(__file__).with_name("fixtures.json").read_text(encoding="utf-8"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live", action="store_true", help="use the fixed public example")
    args = parser.parse_args()
    try:
        data = [fetch(path, payload) for path, payload in REQUESTS] if args.live else sample()
        answer = summarize(data)
    except (ValueError, TypeError, OSError, KeyError, IndexError) as exc:
        parser.exit(1, f"Cannot evaluate the planning response ({type(exc).__name__}). Check the API schema or use the offline example.\n")
    print(json.dumps(answer, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
