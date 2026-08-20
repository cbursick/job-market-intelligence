import duckdb


# Connect to the DuckDB database
conn = duckdb.connect("data/jobs.duckdb")

# Get all job IDs
results = conn.execute("""
    SELECT job_id, title
    FROM jobs
    ORDER BY job_id
""").fetchall()

# Display the jobs
print("Jobs currently in DuckDB:\n")

for job in results:
    print(job)

# Count total jobs
total = conn.execute("""
    SELECT COUNT(*)
    FROM jobs
""").fetchone()[0]

# Count unique job IDs
unique = conn.execute("""
    SELECT COUNT(DISTINCT job_id)
    FROM jobs
""").fetchone()[0]

print(f"\nTotal rows: {total}")
print(f"Unique job IDs: {unique}")

# Close the connection
conn.close()