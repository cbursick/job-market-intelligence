from src.api.client import get_jobs

# Get a small sample of raw jobs directly from Adzuna
data = get_jobs(
    search_term="Data Analyst",
    results_per_page=1
)

# Grab the first raw job from the API response
raw_job = data["results"][0]

# Display every field Adzuna gives us
print("Raw job fields:\n")

for key, value in raw_job.items():
    print(f"{key}: {value}")