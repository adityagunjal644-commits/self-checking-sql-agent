import json, sys, time
from collections import Counter
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "backend" / "app"))
from agent import ask
from db import run_query

J = "FROM customers c JOIN accounts a ON a.customer_id=c.id"
JT = J + " JOIN transactions t ON t.account_id=a.id"
T = "FROM transactions"

TESTS = [
("How many customers are there?", "SELECT COUNT(*) FROM customers"),
("How many accounts are there?", "SELECT COUNT(*) FROM accounts"),
("How many transactions are there?", f"SELECT COUNT(*) {T}"),
("List the names of customers from Pune", "SELECT name FROM customers WHERE city='Pune'"),
("List the names of customers from Nashik", "SELECT name FROM customers WHERE city='Nashik'"),
("Which city does Priya live in?", "SELECT city FROM customers WHERE name='Priya'"),
("How many customers live in each city?", "SELECT city, COUNT(*) FROM customers GROUP BY city"),
("What is the total balance of all accounts?", "SELECT SUM(balance) FROM accounts"),
("What is the average balance of savings accounts?", "SELECT AVG(balance) FROM accounts WHERE account_type='savings'"),
("What is the highest account balance?", "SELECT MAX(balance) FROM accounts"),
("What is the lowest account balance?", "SELECT MIN(balance) FROM accounts"),
("How many accounts are there of each account type?", "SELECT account_type, COUNT(*) FROM accounts GROUP BY account_type"),
("What is the total balance for each account type?", "SELECT account_type, SUM(balance) FROM accounts GROUP BY account_type"),
("Which customer has the highest total balance?", f"SELECT c.name {J} GROUP BY c.id, c.name ORDER BY SUM(a.balance) DESC LIMIT 1"),
("List names of customers with more than one account", f"SELECT c.name {J} GROUP BY c.id, c.name HAVING COUNT(*)>1"),
("What is the total amount of all debit transactions?", f"SELECT SUM(amount) {T} WHERE txn_type='debit'"),
("What is the total amount of all credit transactions?", f"SELECT SUM(amount) {T} WHERE txn_type='credit'"),
("How many debit transactions are there?", f"SELECT COUNT(*) {T} WHERE txn_type='debit'"),
("What is the total debit amount for each category?", f"SELECT category, SUM(amount) {T} WHERE txn_type='debit' GROUP BY category"),
("Which category has the highest total debit amount?", f"SELECT category {T} WHERE txn_type='debit' GROUP BY category ORDER BY SUM(amount) DESC LIMIT 1"),
("What is the total spending on food?", f"SELECT SUM(amount) {T} WHERE category='food' AND txn_type='debit'"),
("How many rent transactions are there?", f"SELECT COUNT(*) {T} WHERE category='rent'"),
("What is the largest single debit amount?", f"SELECT MAX(amount) {T} WHERE txn_type='debit'"),
("What is the average salary transaction amount?", f"SELECT AVG(amount) {T} WHERE category='salary'"),
("How many transactions happened in March 2026?", f"SELECT COUNT(*) {T} WHERE txn_date BETWEEN '2026-03-01' AND '2026-03-31'"),
("What is the total debit amount in January 2026?", f"SELECT SUM(amount) {T} WHERE txn_type='debit' AND txn_date BETWEEN '2026-01-01' AND '2026-01-31'"),
("Who are the top 3 customers by total debit spending?", f"SELECT c.name {JT} WHERE t.txn_type='debit' GROUP BY c.id, c.name ORDER BY SUM(t.amount) DESC LIMIT 3"),
("Which city spent the most on food?", f"SELECT c.city {JT} WHERE t.category='food' AND t.txn_type='debit' GROUP BY c.city ORDER BY SUM(t.amount) DESC LIMIT 1"),
("What is the total travel spending of customers from Mumbai?", f"SELECT SUM(t.amount) {JT} WHERE c.city='Mumbai' AND t.category='travel' AND t.txn_type='debit'"),
("What is the date of the latest transaction?", f"SELECT MAX(txn_date) {T}"),
]

def clean(v):
    if isinstance(v, (int, float, Decimal)):
        return str(round(float(v), 2))
    return str(v).strip().lower()

def matches(expected, got):
    if len(expected) != len(got):
        return False
    left = [Counter(map(clean, r.values())) for r in got]
    for row in expected:
        need = Counter(map(clean, row.values()))
        for i, have in enumerate(left):
            if not need - have:  # extra columns are fine
                left.pop(i)
                break
        else:
            return False
    return True

file = Path(__file__).parent / "results.json"
results = json.loads(file.read_text()) if file.exists() else {}

for n, (question, sql) in enumerate(TESTS, 1):
    if question in results:
        continue
    try:
        answer = ask(question)
        results[question] = {"passed": matches(run_query(sql), answer["rows"]), "sql": answer["sql"]}
    except Exception as e:
        print("Stopped:", e)
        break
    file.write_text(json.dumps(results, indent=2))
    print(n, "PASS" if results[question]["passed"] else "FAIL", question)
    time.sleep(10)  # stay within free limits

passed = sum(r["passed"] for r in results.values())
print(f"Score: {passed}/{len(results)} (tested {len(results)} of {len(TESTS)})")