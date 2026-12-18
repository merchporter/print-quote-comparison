"""Check the recorded example and a changed buyer condition. No network access."""

from example import sample, summarize


def test_example():
    data = sample()
    out = summarize(data)
    assert out["lower_delivered_cost"] == "unresolved"
    assert "shippingCents" in out["changed_fields"]
    pair = data[0]
    pair.update(comparable=True, secondMinusFirstCents=-500)
    assert summarize(data)["b_minus_a_cents"] is None
    pair["first"].update(deliveredCents=134500, flags=[])
    pair["second"].update(deliveredCents=134000, flags=[])
    assert summarize(data)["lower_delivered_cost"] == "B"
    pair["secondMinusFirstCents"] = 500
    assert summarize(data)["lower_delivered_cost"] == "unresolved"


if __name__ == "__main__":
    test_example()
    print("Checks passed.")
