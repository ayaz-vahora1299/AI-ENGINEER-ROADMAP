import sqlite3

# 1. Temporary in-memory SQL database banao
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# 2. Table banao (CREATE)
cursor.execute("""
CREATE TABLE prompts (
    id INTEGER PRIMARY KEY,
    topic TEXT NOT NULL,
    tokens INTEGER
)
""")

# 3. Data daalo (INSERT)
cursor.execute("INSERT INTO prompts (topic, tokens) VALUES ('OOP', 120)")
cursor.execute("INSERT INTO prompts (topic, tokens) VALUES ('RAG', 450)")
cursor.execute("INSERT INTO prompts (topic, tokens) VALUES ('APIs', 200)")

# 4. Data filter karke padho (SELECT + WHERE)
cursor.execute("SELECT topic, tokens FROM prompts WHERE tokens > 150")
rows = cursor.fetchall()

print("Prompts with > 150 tokens:")
for row in rows:
    print(row)

conn.close()
