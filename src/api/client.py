import os                           # Lets Python interact with my computer (Operating System)
import requests                     # Lets Python communicate over the internet
from dotenv import load_dotenv      # Allows python to read the .env file and load those values into memory

load_dotenv()    # Loads in the .env file to this space

APP_ID = os.getenv("ADZUNA_APP_ID")      # Grabs the API ID
APP_KEY = os.getenv("ADZUNA_APP_KEY")    # Grabs the API Key

BASE_URL = "https://api.adzuna.com/v1/api/jobs/us/search"   # Job listings in the U.S. from Adzuna's documentation

def get_jobs(search_term ="Data Analyst", page = 1, results_per_page = 50):
    """Request job postings from the Adzuna API."""

    url = f"{BASE_URL}/{page}"

    params = {
        "app_id": APP_ID,         # Every dictionary item is a query variable. In this instance, we're providing the Application ID
        "app_key": APP_KEY,       # Here we're providing the API Key
        "what": search_term,   # Here we're filtering search results by Data Analyst jobs
     "results_per_page": results_per_page,    # Here we're requesting only 50 jobs
    }
    
    response = requests.get(url, params=params)  # "Send a GET request to this endpoint using these parameters" (Go ask Adzuna for 5 Data Analyst jobs)

    if response.status_code == 200:    # If this outputs "200", then this means the API call request worked
        return response.json()         # Grab the JSON (from the API) from the response
    
    raise Exception(f"Request failed with status code {response.status_code}")