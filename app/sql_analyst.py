import re
import pandas as pd
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from app.database import get_schema_summary, execute_read_only_sql

load_dotenv()

def _extract_text(content) -> str:
    if isinstance(content, list):
        return "".join([block.get("text", "") for block in content if isinstance(block, dict)])
    return str(content)

def _clean_sql(raw_sql: str) -> str:
    cleaned = re.sub(r"```sql|```", "", raw_sql, flags=re.IGNORECASE).strip()
    return cleaned.rstrip(";")

class NLToSQLAnalyst:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite", temperature=0)

    def generate_sql(self, question: str, schema: str, error_feedback: str = "") -> str:
        system_msg = (
            "You are a senior data engineer. Convert the user's question into a valid SQLite SELECT query "
            "using ONLY the provided database schema. Return ONLY the raw SQL query with no markdown or explanation."
        )
        human_msg = f"Schema:\n{schema}\n\nQuestion: {question}"
        if error_feedback:
            human_msg += f"\n\nYour previous SQL query failed with this error:\n{error_feedback}\nFix the SQL query."

        prompt = ChatPromptTemplate.from_messages([
            ("system", system_msg),
            ("human", "{input_text}")
        ])
        response = (prompt | self.llm).invoke({"input_text": human_msg})
        return _clean_sql(_extract_text(response.content))

    def summarize_results(self, question: str, sql: str, df: pd.DataFrame) -> str:
        if df.empty:
            return "The query ran successfully, but no matching records were found."

        preview_csv = df.head(20).to_csv(index=False)
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are a business intelligence analyst. Summarize the SQL query results into 2-3 clear, executive bullet points with exact numbers."),
            ("human", "Question: {question}\nSQL Used: {sql}\nResults (CSV):\n{data}")
        ])
        response = (prompt | self.llm).invoke({
            "question": question,
            "sql": sql,
            "data": preview_csv
        })
        return _extract_text(response.content)

    def ask(self, question: str, max_retries: int = 2) -> dict:
        schema = get_schema_summary()
        error_msg = ""
        sql_query = ""
        attempts = 0

        for attempt in range(max_retries + 1):
            attempts = attempt + 1
            sql_query = self.generate_sql(question, schema, error_msg)
            try:
                df = execute_read_only_sql(sql_query)
                insight = self.summarize_results(question, sql_query, df)
                return {
                    "success": True,
                    "sql_query": sql_query,
                    "dataframe": df,
                    "insight": insight,
                    "attempts": attempts,
                    "error": ""
                }
            except Exception as e:
                error_msg = str(e)
                if "Security Guardrail" in error_msg:
                    break

        return {
            "success": False,
            "sql_query": sql_query,
            "dataframe": pd.DataFrame(),
            "insight": "",
            "attempts": attempts,
            "error": error_msg
        }
