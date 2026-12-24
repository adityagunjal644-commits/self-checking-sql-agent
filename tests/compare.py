import sys, time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "app"))
from agent import ask
from db import run_query

JT = "FROM customers c JOIN accounts a ON a.customer_id=c.id JOIN transactions t ON t.account_id=a.id"
SPEND = f"WITH s AS (SELECT c.id, c.name, c.city, SUM(t.amount) total {JT} WHERE t.txn_type='debit' GROUP BY c.id, c.name, c.city)"

TESTS = [
("Which customers spent more in total debits than the average customer? Give names.",
 f"{SPEND} SELECT name FROM s WHERE total > (SELECT AVG(total) FROM s)"),
("For each city, which customer has the highest total debit spending? Give city and name.",
 f"{SPEND} SELECT city, name FROM s WHERE total = (SELECT MAX(total) FROM s x WHERE x.city=s.city)"),
("Which customer has the second highest total account balance? Give the name.",
 "SELECT c.name FROM customers c JOIN accounts a ON a.customer_id=c.id GROUP BY c.id, c.name ORDER BY SUM(a.balance) DESC LIMIT 1 OFFSET 1"),
("What percentage of all debit spending is on food? Round to 2 decimals.",
 "SELECT ROUND(100*SUM(IF(category='food',amount,0))/SUM(amount),2) FROM transactions WHERE txn_type='debit'"),
("In which month number of 2026 was total debit spending highest?",
 "SELECT MONTH(txn_date) FROM transactions WHERE txn_type='debit' GROUP BY MONTH(txn_date) ORDER BY SUM(amount) DESC LIMIT 1"),
("Which customers have both a savings and a current account? Give names.",
 "SELECT c.name FROM customers c JOIN accounts a ON a.customer_id=c.id WHERE a.account_type IN ('savings','current') GROUP BY c.id, c.name HAVING COUNT(DISTINCT a.account_type)=2"),
("Which account ids have never received a salary?",
 "SELECT id FROM accounts WHERE id NOT IN (SELECT account_id FROM transactions WHERE category='salary')"),
("What is the average number of transactions per account, rounded to 2 decimals?",
 "SELECT ROUND((SELECT COUNT(*) FROM transactions)/(SELECT COUNT(*) FROM accounts),2)"),
]

def clean(v):
    try:
        return str(round(float(v), 2))
    except (TypeError, ValueError):
        return str(v).strip().lower()

def matches(expected, got):
    if len(expected) != len(got):
        return False
    left = [Counter(map(clean, r.values())) for r in got]
    for row in expected:
        need = Counter(map(clean, row.values()))
        for i, have in enumerate(left):
            if not need - have:
                left.pop(i)
                break
        else:
            return False
    return True

for use_review in (False, True):
    passed, seconds = 0, 0
    for question, sql in TESTS:
        start = time.time()
        answer = ask(question, use_review=use_review)
        seconds += time.time() - start
        ok = matches(run_query(sql), answer["rows"])
        passed += ok
        print("PASS" if ok else "FAIL", question)
        time.sleep(15)
    name = "With" if use_review else "Without"
    print(f"{name} review: {passed}/{len(TESTS)}, {seconds/len(TESTS):.1f}s per question\n")

