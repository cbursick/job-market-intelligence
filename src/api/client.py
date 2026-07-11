import os                           # Lets Python interact with my computer (Operating System)
import requests                     # Lets Python communicate over the internet
from dotenv import load_dotenv      # Allows python to read the .env file and load those values into memory

load_dotenv()    # Loads in the .env file to this space

APP_ID = os.getenv("ADZUNA_APP_ID")      # Grabs the API ID
APP_KEY = os.getenv("ADZUNA_APP_KEY")    # Grabs the API Key

BASE_URL = "https://api.adzuna.com/v1/api/jobs/us/search/1"   # Job listings in the U.S. from Adzuna's documentation

params = {
    "app_id": APP_ID,         # Every dictionary item is a query variable. In this instance, we're providing the Application ID
    "app_key": APP_KEY,       # Here we're providing the API Key
    "what": "Data Analyst",   # Here we're filtering search results by Data Analyst jobs
    "results_per_page": 5,    # Here we're requesting only 5 jobs
}

response = requests.get(BASE_URL, params=params)      # "Send a GET request to this endpoint using these parameters" (Go ask Adzuna for 5 Data Analyst jobs)


if response.status_code == 200:        # If this outputs "200", then this means the API call request worked
    data = response.json()        # Parse the JSON (from the API) from the response and convert it into a python dictionary (data)
    print(data.keys())            # dictionary keys: 'count', '__CLASS__', 'mean', 'results' -----> We will mainly care about the 'results'
else:
    print(f"Request failed with status code {response.status_code}")



##print(type(data['results']))  # Determine the data type of the 'results' value (it's a list of job postings)
##print(len(data['results']))   # Count how many job postings were retuned by the API (we requested 5)

first_job = data["results"][0]   # Access the first job posting in the list

##print(type(first_job))      # Determine the data type of an individual job posting (it's a dictionary)
##print(first_job.keys())     # Display all available fields (keys) within a single job posting so we know what data we can extract (dictionary keys: 'company', 'category', 'latitude', 'title', 'id', 'location', 'created', 'redirect_url', 'longitude', 'salary_is_predicted', 'salary_max', 'description', '__CLASS__', 'adref', 'salary_min')

# We are looking to answer questions like:
# 1. What skills are employers looking for
# 2. Which cities have the most DA/DS/DE jobs
# 3. What is the average salary by state
# 4. Which companies are hiring the most
# 5. Which technologies (SQL, Python, etc.) appear most often?

# To answer these questions and based off our metadata fields within each individual job posting, we want to collect
# 'id', 'title', 'company', 'location', 'salary_min', 'salary_max', 'description', 'created', 'category', 'redirect_url'

print("\n" + "=" * 60)
print("Inspecting First Job Posting")
print("=" * 60)

print("\nJob ID:")
print(first_job["id"])

print("\nJob Title:")
print(first_job["title"])

print("\nCompany:")
print(first_job["company"])            # the 'company' field contains a nested dictionary

print("\nLocation:")
print(first_job["location"])           # the 'location' field contains a nested dictionary

print("\nCategory:")
print(first_job["category"])           # the 'category' field contains a nested dictionary

print("\nMinimum Salary:")
print(first_job["salary_min"])

print("\nMaximum Salary:")
print(first_job["salary_max"])

print("\nDate Posted:")
print(first_job["created"])

print("\nJob Description:")
print(first_job["description"])

print("\nJob URL:")
print(first_job["redirect_url"])

print("\n" + "=" * 60)
print("End of Inspection")
print("=" * 60)