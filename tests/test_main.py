from app.main import run


def test_run_returns_str(tmp_path):
    p = tmp_path / "orders.json"
    p.write_text('[{"status":"paid","amount":10}]', encoding='utf-8')
    out = run(str(p))
    assert isinstance(out, str)
    assert "Paid Orders" in out
