"""
pytest tests for sql safety checks.
Run: pytest tests/test_sql_validation.py
"""
from sql_qa_safe import is_safe_sql, enforce_limit

def test_is_safe_sql_select_ok():
    assert is_safe_sql("SELECT id, name FROM patients") is True

def test_is_safe_sql_deny_update():
    assert is_safe_sql("UPDATE patients SET name='x'") is False

def test_is_safe_sql_semicolon_block():
    assert is_safe_sql("SELECT * FROM patients; DROP TABLE patients;") is False

def test_enforce_limit_appends():
    sql = "SELECT * FROM patients"
    out = enforce_limit(sql, max_rows=50)
    assert "LIMIT 50" in out.lower()

def test_enforce_limit_replace():
    sql = "SELECT * FROM patients LIMIT 200"
    out = enforce_limit(sql, max_rows=20)
    assert "LIMIT 20" in out.lower()
