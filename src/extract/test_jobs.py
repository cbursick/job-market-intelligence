from src.api.client import get_jobs
from src.extract.jobs import clean_jobs
from src.load.jobs import load_jobs

# Get the raw job data from the API
data = get_jobs()

# Extract a list of raw job title postings
raw_jobs = data["results"]

# Clean it
cleaned_jobs = clean_jobs(raw_jobs)

# Load jobs into DuckDB database
load_jobs(cleaned_jobs)

# Display how many jobs were extracted and cleaned
print(f"Extracted {len(raw_jobs)} jobs")
print(f"Cleaned {len(cleaned_jobs)} jobs")

# Display the first cleaned job to verify the transformation
print("\nFirst cleaned job:")
print(cleaned_jobs[0])