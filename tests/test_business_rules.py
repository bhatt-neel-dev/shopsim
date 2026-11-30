from shopsim.common import bugs


def test_order_business_rule_inputs_are_safe():
    assert bugs._apply_coupon({"coupon": None}) == ""
    assert bugs._apply_coupon("not-a-mapping") == ""
    assert bugs._resolve_tax_rate("BR-SP") == 0.0
    assert bugs._resolve_tax_rate(None) == 0.0
    assert bugs._split_shipment([1, 2], []) == 0
    assert bugs._split_shipment(None, ["warehouse"]) == 0
    assert bugs._parse_quantity("three") == 0
    assert bugs._format_price(42.5, "USD ") == "USD 42.50"
    assert bugs._format_price("invalid", None) == "0.00"
    assert bugs._pick_variant("not-a-list", 0) == {}
    assert bugs._risk_model_score(None) == 0.0
    assert bugs._decode_partner_payload("not-json") == {}
    assert bugs._fx_rate(None) == 1.0


def test_exception_fault_does_not_raise_for_malformed_rule_inputs(monkeypatch):
    for service in ("catalog", "orders", "payments", "web"):
        monkeypatch.setattr(bugs.random, "choice", lambda rules: rules[0])
        bugs.run_business_rules(service)
