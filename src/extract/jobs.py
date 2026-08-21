# Cleans individual jobs (directions for cleaning one record)
def clean_job(job):
    """Convert ONE raw Adzuna job positing into a clean dictionary."""

    cleaned_job = {
        "job_id": job["id"],
        "title": job["title"],
        "company": job["company"]["display_name"],        # 'company' was a nested dictionary, but now it's flattened
        "location": job["location"]["display_name"],      # 'location' was a nested dictionary, but now it's flattened
        "latitude": job.get("latitude"),                  # returns None if "latitude" is missing
        "longitude": job.get("longitude"),                # returns None if "longitude" is missing
        "category": job["category"]["label"],             # 'category' was a nested dictionary, but now it's flattened
        "salary_min": job["salary_min"],
        "salary_max": job["salary_max"],
        "salary_is_predicted": job["salary_is_predicted"],
        "created": job["created"],
        "description": job["description"],
        "job_url": job["redirect_url"]
    }

    return cleaned_job


# Organizes individual clean jobs into a list (knows how to process an entire dataset by repeatedly calling 'clean_job()')
def clean_jobs(raw_jobs):
    """Convert a LIST of raw Adzuna job postings into clean dictionaries"""

    cleaned_jobs = []

    for job in raw_jobs:
        cleaned_jobs.append(clean_job(job))

    return cleaned_jobs

