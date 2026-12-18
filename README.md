# Compare two print quotes on the same merchandise brief

**[Try the Postman collection](https://raw.githubusercontent.com/merchporter/print-quote-comparison/main/MerchPorter-quote-checks.postman_collection.json)** · [MerchPorter developer hub](https://merchporter.com/developers)

In Postman, select **Import** and paste the collection link. Run all three requests to check a tote quote, compare two bids with missing freight, then see how USD 60 in confirmed freight changes the result. The ten assertions use sample data. No API key or order is required.

A supplier offers embroidered caps at USD 15 each. Another offers USD 14.50. At 80 caps the second offer saves USD 40 on merchandise. It also carries a higher setup fee and a freight charge missing from the first offer.

[MerchPorter](https://merchporter.com/) can compare two quotes or two revisions with a single set of requirements. This example gives an agent a defensible answer when both bids look inexpensive.

## Try this with an agent

> Compare both offers for 80 embroidered caps with a USD 1,500 ceiling. Show changes by line and tell me whether there is enough information to choose a lower delivered cost.

## How it works

Pass `requirements`, `first` and `second` to `compare_print_quotes` or `POST /v1/quote-comparisons`. Read the [quote comparison documentation](https://merchporter.com/docs#shop-reviews) before sending redacted supplier terms.

| Cost in USD | A | B |
|---|---:|---:|
| 80 caps | 1,200 | 1,160 |
| Setup | 40 | 60 |
| Freight | Unknown | 120 |
| Known charges | 1,240 | 1,340 |

Hold artwork, destination, currency, quantity, arrival date and tax basis constant. If a vendor changes the embroidery area, resolve that specification before comparing money.

## Run the example

Python 3.10 or later, standard library only. From the repository directory run the following commands.

```sh
python example.py
python test_example.py
```

The fixture returns comparable=false. Freight of USD 100 on A would make the two totals equal if all other costs held. A cheaper unit price alone cannot resolve the decision. Check the outstanding flags on both bids.

## Reproduce the request

Run `python example.py --live` to send the fixed example below to `merchporter.com`. The default run reads `fixtures.json` offline. The live example requires no API key and makes no purchase.

```text
POST /v1/quote-comparisons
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
```

Use the [single-quote checklist](https://github.com/merchporter/printer-quote-checker) to gather missing terms. In a [MerchPorter quote review](https://merchporter.com/check), only mark delivery or commercial terms confirmed when the buyer has verified them.

---

Published by MerchPorter · Agent examples · 03 / 10 · API sample checked December 18, 2026. Offline data is illustrative.
