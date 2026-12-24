import mysql.connector
from db import run_query
from llm import question_to_sql, review_sql
from validator import is_safe

def ask(question, max_tries=3, use_review=True):
    request = question
    history = []
    result = {}

    for attempt in range(1, max_tries + 1):
        sql = question_to_sql(request)
        if sql.startswith(("CANNOT:", "CLARIFY:")):
            message = sql.split(":", 1)[1].strip()
            return {"sql": "", "rows": [], "message": message,
                    "tries": attempt, "history": history}

        if not is_safe(sql):
            problem = "Blocked: only one SELECT on the listed tables is allowed."
        else:
            try:
                rows = run_query(sql)
                review = review_sql(question, sql) if use_review else "OK"
                verified = review.upper().rstrip(".") == "OK"
                result = {"sql": sql, "rows": rows, "verified": verified}
                problem = None if verified else review
            except mysql.connector.Error as e:
                problem = str(e)

        history.append({"try": attempt, "sql": sql, "problem": problem})
        if problem is None:
            break
        request = f"{question}\nLast query:\n{sql}\nProblem: {problem}\nFix it."

    if not result:
        result = {"sql": sql, "rows": [], "error": problem}
    result["tries"] = len(history)
    result["history"] = history
    return result

if __name__ == "__main__":
    print(ask(input("Ask a question: ")))