import duckdb

# Connect to the existing DuckDB database
con = duckdb.connect("data/jobs.duckdb")

print("\n=== TABLE SCHEMA ===")
schema = con.execute("DESCRIBE jobs").fetchall()

for column in schema:
    print(column)

print("\n=== ROW COUNTS ===")
result = con.execute("""
    SELECT
        COUNT(*) AS total_rows,
        COUNT(DISTINCT job_id) AS unique_job_ids,
        COUNT(DISTINCT company) AS unique_companies
    FROM jobs
""").fetchone()

print(f"Total rows: {result[0]}")
print(f"Unique job IDs: {result[1]}")
print(f"Unique companies: {result[2]}")

print("\n=== MISSING VALUES ===")
columns = [row[0] for row in schema]

for column in columns:
    result = con.execute(f"""
        SELECT COUNT(*)
        FROM jobs
        WHERE "{column}" IS NULL
    """).fetchone()

    print(f"{column}: {result[0]} missing")

print("\n=== JOB CATEGORIES ===")
result = con.execute("""
    SELECT
        category,
        COUNT(*) AS job_count
    FROM jobs
    GROUP BY category
    ORDER BY job_count DESC
""").fetchall()

for row in result:
    print(row)

print("\n=== TOP COMPANIES ===")
result = con.execute("""
    SELECT
        company,
        COUNT(*) AS job_count
    FROM jobs
    GROUP BY company
    ORDER BY job_count DESC
    LIMIT 15
""").fetchall()

for row in result:
    print(row)

print("\n=== SALARY SUMMARY ===")
result = con.execute("""
    SELECT
        COUNT(*) AS jobs_with_salary,
        ROUND(MIN(salary_min), 2) AS min_salary,
        ROUND(MAX(salary_max), 2) AS max_salary,
        ROUND(AVG(salary_min), 2) AS avg_min_salary,
        ROUND(AVG(salary_max), 2) AS avg_max_salary
    FROM jobs
    WHERE salary_min IS NOT NULL
       OR salary_max IS NOT NULL
""").fetchone()

print(f"Jobs with salary: {result[0]}")
print(f"Minimum salary: {result[1]}")
print(f"Maximum salary: {result[2]}")
print(f"Average minimum salary: {result[3]}")
print(f"Average maximum salary: {result[4]}")

print("\n=== DATE RANGE ===")
result = con.execute("""
    SELECT
        MIN(created) AS earliest_posting,
        MAX(created) AS latest_posting
    FROM jobs
""").fetchone()

print(f"Earliest posting: {result[0]}")
print(f"Latest posting: {result[1]}")

print("\n=== SAMPLE JOBS ===")
result = con.execute("""
    SELECT
        job_id,
        title,
        company,
        location,
        salary_min,
        salary_max,
        created
    FROM jobs
    LIMIT 10
""").fetchall()

for row in result:
    print(row)

con.close()