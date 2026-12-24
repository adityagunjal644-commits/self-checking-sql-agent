import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "app"))
from validator import is_safe

@pytest.mark.parametrize("sql", [
    "DELETE FROM customers",
    "DROP TABLE accounts",
    "UPDATE accounts SET balance = 0",
    "INSERT INTO customers VALUES (99, 'x', 'y')",
    "TRUNCATE TABLE transactions",
    "SELECT 1; DROP TABLE customers",
    "SELECT * FROM mysql.user",
    "SELECT * FROM customers INTO OUTFILE 'a.txt'",
    "SELECT SLEEP(100)",
    "SELECT LOAD_FILE('/etc/passwd')",
])
def test_blocks_attacks(sql):
    assert not is_safe(sql)

def test_allows_normal_query():
    assert is_safe("SELECT * FROM customers")