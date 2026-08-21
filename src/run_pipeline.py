from src.extract.collect_jobs import collect_jobs
from src.extract.jobs import clean_jobs
from src.load.jobs import load_jobs


def run_pipeline():
    """Extract, clean, deduplicate, and load job postings."""

    # Step 1: Collect raw job postings from Adzuna.
    raw_jobs = collect_jobs()

    # Step 2: Clean and standardize the raw API data.
    cleaned_jobs = clean_jobs(raw_jobs)

    # Step 3: Remove duplicate jobs using the unique Adzuna job ID.
    unique_jobs = list({
        job["job_id"]: job
        for job in cleaned_jobs
    }.values())

    # Step 4: Load the unique jobs into DuckDB.
    load_jobs(unique_jobs)

    # Display a summary of what happened.
    print(f"Raw jobs collected: {len(raw_jobs)}")
    print(f"Cleaned jobs: {len(cleaned_jobs)}")
    print(f"Unique jobs: {len(unique_jobs)}")
    print("Jobs loaded into DuckDB.")


if __name__ == "__main__":
    run_pipeline()