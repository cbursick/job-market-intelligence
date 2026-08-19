# Development Notes

This document contains notes gathered while exploring the Adzuna API and developing the Job Market Intelligence project.

---

# Project Goal

The purpose of this project is to build an end-to-end data pipeline that collects job postings and answers questions such as:

- What skills are employers looking for?
- Which cities have the most Data Analyst, Data Scientist, and Data Engineer jobs?
- What is the average salary by location?
- Which companies are hiring the most?
- Which technologies (Python, SQL, Power BI, Tableau, dbt, etc.) appear most frequently?

---

# API Overview

Base URL

https://api.adzuna.com/v1/api/jobs/us/search/1

HTTP Method

GET

Authentication

- app_id
- app_key

Important Query Parameters

- what
- results_per_page
- where (optional)
- sort_by (optional)

---

# API Response Structure

Top-level JSON object:

```python
dict_keys([
    "count",
    "__CLASS__",
    "mean",
    "results"
])
```

Important fields:

- count
  Total number of jobs matching the search.

- results
  List containing individual job postings.

---

# Individual Job Structure

Each item inside "results" is a dictionary.

Available fields include:

```python
dict_keys([
    "id",
    "title",
    "company",
    "location",
    "salary_min",
    "salary_max",
    "description",
    "created",
    "category",
    "redirect_url",
    "latitude",
    "longitude",
    "salary_is_predicted",
    "__CLASS__",
    "adref"
])
```

---

# Nested Dictionaries

Some fields contain additional dictionaries.

Company

```python
{
    "display_name": "Jobot",
    "__CLASS__": ...
}
```

Useful field:

```python
company["display_name"]
```

---

Location

```python
{
    "display_name": "Dallas, Dallas County",
    "area": [...],
    "__CLASS__": ...
}
```

Useful field:

```python
location["display_name"]
```

---

Category

```python
{
    "label": "IT Jobs",
    "tag": "it-jobs"
}
```

Useful field:

```python
category["label"]
```

---

# Flattening

The API returns nested JSON objects.

Example:

```python
company = {
    "display_name": "Jobot"
}
```

Our pipeline converts this into

```python
company = "Jobot"
```

Flattening makes the data much easier to load into DuckDB, transform with SQL/dbt, and visualize in Power BI.

This logic lives in:

```
src/extract/jobs.py
```

---

# Current Pipeline

Adzuna API

↓

client.py

↓

Raw JSON

↓

jobs.py

↓

Clean Python dictionaries

↓

DuckDB (future)

↓

dbt (future)

↓

Power BI Dashboard (future)

---

# Important Python Concepts Learned

load_dotenv()

Loads environment variables from the .env file.

---

os.getenv()

Retrieves values stored inside the .env file.

Example:

```python
APP_ID = os.getenv("ADZUNA_APP_ID")
```

---

requests.get()

Sends an HTTP GET request.

Example:

```python
response = requests.get(BASE_URL, params=params)
```

---

# Why We Are Creating `jobs.duckdb`

This line:

```python
conn = duckdb.connect("data/jobs.duckdb")
```

creates, or opens, a local DuckDB database file. A database file is a persistent place to store structured data on disk.

Think of it like:

```text
jobs.duckdb
└── jobs table
    ├── job 1
    ├── job 2
    ├── job 3
    └── ...
```

This is different from the Python list named `cleaned_jobs`.

The Python list:

```python
cleaned_jobs
```

only exists while the Python script is running. It stores the cleaned jobs temporarily in the program's memory. When the script ends, that list disappears unless it has been written to a file or database.

The DuckDB database:

```text
data/jobs.duckdb
```

is saved on disk. The data remains available after the Python script finishes, so it can be queried later with SQL, transformed with dbt, or connected to by analytics tools.

## How the Python List Becomes Database Rows

The loading function receives the list:

```python
load_jobs(cleaned_jobs)
```

Each item in `cleaned_jobs` is one Python dictionary representing one job:

```python
{
    "job_id": "5847623425",
    "title": "Financial Data Analyst",
    "company": "Foothill Credit Union",
    "location": "Arcadia, Los Angeles County"
}
```

The `jobs` table stores the same information in rows and columns:

```text
job_id      | title                   | company               | location
------------|-------------------------|-----------------------|------------------------
5847623425  | Financial Data Analyst  | Foothill Credit Union  | Arcadia, Los Angeles County
```

The loader loops through the list and inserts one row for each dictionary. The dictionary keys become the database columns, and the dictionary values become the values in each row.

In short:

```text
cleaned_jobs list in memory
            ↓
        load_jobs()
            ↓
jobs table in data/jobs.duckdb
```

The list is the temporary handoff between the extraction and loading steps. DuckDB is the longer-term storage layer for the pipeline.

The current loader uses `INSERT INTO`, so running it repeatedly adds the jobs to the table again. Later, the pipeline may add deduplication or a replace/upsert strategy to prevent duplicate postings.

---

response.json()

Converts JSON into a Python dictionary.

---

Dictionary Access

Example:

```python
job["title"]
```

Nested dictionary:

```python
job["company"]["display_name"]
```

---

Lists

The "results" field is a list.

Access first job:

```python
first_job = data["results"][0]
```

---

# Lessons Learned

- (REST) APIs commonly return nested JSON.
- Nested JSON usually needs to be flattened before loading into a database.
- Separate responsibilities across modules.
- client.py should only retrieve data.
- jobs.py should only clean and transform data.
- Exploratory code should stay outside production modules.
- Keeping functions small and focused makes the project easier to maintain.
