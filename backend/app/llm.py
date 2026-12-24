from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).parent.parent / ".env")

SCHEMA = """
customers(id, name, city)
accounts(id, customer_id, account_type, balance)
transactions(id, account_id, txn_date, txn_type, category, amount)
txn_type is 'credit' or 'debit'.
"""

def question_to_sql(question):
    client = genai.Client()
    prompt = f"""Write one MySQL SELECT query for this question.
Tables:
{SCHEMA}
Question: {question}
Rules:
- If these tables don't hold the information, reply: CANNOT: short reason
- If the question is too vague, reply: CLARIFY: one short question
- Otherwise reply with only the SQL."""
    reply = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
    return reply.output_text.replace("```sql", "").replace("```", "").strip()
def review_sql(question, sql):
    client = genai.Client()
    prompt = f"""You are checking another AI's work.
Tables:
{SCHEMA}
Question: {question}
SQL: {sql}
If the SQL correctly answers the question, reply with only OK.
Otherwise say what is wrong in one short sentence."""
    reply = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
    return reply.output_text.strip()
if __name__ == "__main__":
    print(question_to_sql("What is the total balance of each customer?"))