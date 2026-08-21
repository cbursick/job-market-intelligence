import duckdb


def load_jobs(cleaned_jobs):
    # Connect to the DuckDB database
    conn = duckdb.connect("data/jobs.duckdb")

    # Create the jobs table
    conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            job_id VARCHAR PRIMARY KEY,
            title VARCHAR,
            company VARCHAR,
            location VARCHAR,
            latitude DOUBLE,
            longitude DOUBLE,
            category VARCHAR,
            salary_min DOUBLE,
            salary_max DOUBLE,
            salary_is_predicted INTEGER,
            created TIMESTAMP,
            description VARCHAR,
            job_url VARCHAR
        )
    """)

    # Insert the cleaned jobs into the table
    conn.executemany("""
        INSERT INTO jobs (
            job_id,
            title,
            company,
            location,
            latitude,
            longitude,
            category,
            salary_min,
            salary_max,
            salary_is_predicted,
            created,
            description,
            job_url
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT (job_id) DO NOTHING         -- This line ensures that if a job with the same job_id already exists, it won't be inserted again, preventing duplicates.
    """, [
        (
            job["job_id"],
            job["title"],
            job["company"],
            job["location"],
            job["latitude"],
            job["longitude"],
            job["category"],
            job["salary_min"],
            job["salary_max"],
            job["salary_is_predicted"],
            job["created"],
            job["description"],
            job["job_url"]
        )
        for job in cleaned_jobs
    ])

    conn.close()