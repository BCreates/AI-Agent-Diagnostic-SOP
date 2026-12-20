from back_office_check.check import report, top_three


def test_fills_from_defaults():
    assert top_three("dental", ["social"]) == ["social", "reviews", "booking"]


def test_keeps_three_picks():
    assert top_three("shop", ["data", "reviews", "leads"]) == ["reviews", "leads", "data"]


def test_hours_sum():
    r = report("real_estate", [], "10 to 20")
    assert r["hours_back_estimate"] == [6, 11]
    assert r["note"] is None


def test_light_admin_note():
    assert report("coaching", [], "Under 5")["note"]
