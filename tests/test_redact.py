from redact import compile_rules, redact_text

def test_redacts_email():
    text = "mail: max@test.de"
    out, stats = redact_text(text, compile_rules())
    assert "[REDACTED_EMAIL]" in out
    assert stats["email"] == 1

def test_redacts_ipv4():
    text = "ip 203.0.113.42"
    out, stats = redact_text(text, compile_rules())
    assert "[REDACTED_IP]" in out
    assert stats["ipv4"] == 1

def test_redacts_iban():
    text = "iban DE44500105175407324931"
    out, stats = redact_text(text, compile_rules())
    assert "[REDACTED_IBAN]" in out
    assert stats["iban"] == 1

def test_redacts_url_when_enabled():
    text = "link https://example.com/reset?token=abc"
    out, stats = redact_text(text, compile_rules(redact_urls=True))
    assert "[REDACTED_URL]" in out
    assert stats["url"] == 1
