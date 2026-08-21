# Import the function that communicates with the Adzuna API
from src.api.client import get_jobs

# Import the function that cleans a list of raw job postings
from src.extract.jobs import clean_jobs


# These are the different job categories we want to collect.
# Each search term will be sent to the Adzuna API separately.
SEARCH_TERMS = [
    "Data Analyst",
    "Business Analyst",
    "Data Scientist",
    "Data Engineer",
    "Analytics Engineer",
    "Business Intelligence Analyst"
]


def collect_jobs(pages=3, results_per_page=50):
    """
    Collect raw job postings across multiple search terms and API pages.

    By default, we collect 3 pages for each of the 6 search terms.
    This gives us multiple job-market categories while keeping the
    number of API requests manageable.
    """

    # This list will hold every raw job returned by the API.
    raw_jobs = []

    # Loop through each job category we want to search for.
    for search_term in SEARCH_TERMS:

        # For each search term, request multiple pages of results.
        # range(1, pages + 1) gives us pages 1, 2, and 3 when pages=3.
        for page in range(1, pages + 1):

            # Request one page of jobs from Adzuna.
            data = get_jobs(
                search_term=search_term,
                page=page,
                results_per_page=results_per_page
            )

            # Add the jobs from this API response to our overall list.
            raw_jobs.extend(data["results"])

    # Return all of the raw jobs collected from every search and page.
    return raw_jobs


# This code only runs when this file is executed directly.
# It will not run if collect_jobs() is imported into another Python file.
if __name__ == "__main__":

    # Extract raw job postings from Adzuna.
    raw_jobs = collect_jobs()

    # Clean and standardize the raw API data so that each job
    # has a consistent structure that we can work with.
    cleaned_jobs = clean_jobs(raw_jobs)

    # Remove duplicate job postings using the Adzuna job ID.
    #
    # The job ID is used as the dictionary key, which means each
    # ID can only appear once. Calling .values() gives us the
    # unique job records, and list() converts them back into a list.
    unique_jobs = list({
        job["job_id"]: job
        for job in cleaned_jobs
    }.values())

    # Display a summary so we can verify that the extraction
    # and cleaning process worked as expected.
    print(f"Raw jobs collected: {len(raw_jobs)}")
    print(f"Cleaned jobs: {len(cleaned_jobs)}")
    print(f"Unique jobs: {len(unique_jobs)}")