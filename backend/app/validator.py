import sqlglot
from sqlglot import exp

ALLOWED_TABLES = {"customers", "accounts", "transactions"}
BLOCKED = {"SLEEP", "BENCHMARK", "LOAD_FILE", "GET_LOCK"}
def is_safe(sql):
    try:
        statements = [s for s in sqlglot.parse(sql, read="mysql") if s]
    except sqlglot.errors.SqlglotError:
        return False

    # only one command, and it must be a SELECT-type query
    if len(statements) != 1 or not isinstance(statements[0], exp.Query):
        return False

    query = statements[0]
    if query.find(exp.Into):  # no writing results elsewhere
        return False

    # temporary names created by WITH are fine
    for func in query.find_all(exp.Anonymous):
        if func.name.upper() in BLOCKED:
            return False
    temp_names = {c.alias.lower() for c in query.find_all(exp.CTE)}
    for table in query.find_all(exp.Table):
        if table.db or table.name.lower() not in ALLOWED_TABLES | temp_names:
            return False
    return True

if __name__ == "__main__":
    print(is_safe("SELECT * FROM customers"))
    print(is_safe("DELETE FROM customers"))
    print(is_safe("SELECT 1; DROP TABLE customers"))