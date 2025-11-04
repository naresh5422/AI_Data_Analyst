## 1. Extracted the Schema
import json
import re
import sqlite3
from sqlalchemy import create_engine, inspect
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

db_url = "sqlite:///amazon.db"

def extract_schema(db_url):
    engine = create_engine(db_url)
    inspector = inspect(engine)
    sc = {}
    for t in inspector.get_table_names():
        col = inspector.get_columns(t)
        sc[t] = [c['name'] for c in col]
    return json.dumps(sc)

## 2. Text-to-SQL Conversion (DeepSeek with Ollama)

def text_to_sql(schema, user_prompt):
    SYSTEM_SCRIPT = """
    You are an expert in converting natural language queries into SQL queries. Given a database schema 
    and a user prompt, genertate the corresponding valid SQL query that answers the prompt.
    Only use the tables and columns present in the schema.
    Ensure the SQL query is syntactically correct and optimized for performance.
    And Avoid using any unsupported features, Output only the SQL
    """
    prompt_template = ChatPromptTemplate.from_messages([('system', SYSTEM_SCRIPT),
                                                    ('user', 'Database Schema: {schema}\n\nUser Prompt: {user_prompt}\n\nSQL Query:')
                                                    ])
    model = OllamaLLM(model = 'deepseek-r1:8b')
    chain = prompt_template | model
    raw_respo = chain.invoke({'schema': schema, 'user_prompt': user_prompt})
    cleaned_respo = re.sub(r'<think>.*?</think>', "", raw_respo, flags=re.DOTALL)
    return cleaned_respo.strip()

def get_data_from_database(user_prompt):
    db_path = 'amazon.db'
    schema = extract_schema(db_url)
    sql_query = text_to_sql(schema, user_prompt)
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    results = cursor.execute(sql_query).fetchall()
    conn.close()
    return results

# Succefully get the results
# print("Result:", results)

## 3. Build Streamlit App



