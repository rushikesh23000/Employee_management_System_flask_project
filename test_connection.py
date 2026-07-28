import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="employee_db",
        user="postgres",
        password="d05096523",
        port="5432"
    )

    print("✅ Database Connected Successfully!")

    conn.close()

except Exception as e:
    print("❌ Error:")
    print(e)