from google import genai
from llm import SCHEMA  # importing llm also loads .env


def explain_sql(sql):
    client = genai.Client()
    prompt = f"""Tables:
{SCHEMA}
In one short sentence of simple English, say what this query returns.
No SQL words.
{sql}"""
    reply = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
    return reply.output_text.strip()