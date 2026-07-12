from src.api.client import get_jobs
from src.extract.jobs import clean_job

# Get the raw API response
data = get_jobs()

# Grab the first job posting
first_job = data["results"][0]

# Clean it
cleaned = clean_job(first_job)

# Display the result
print(cleaned)