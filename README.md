# API JSON ETL Pipeline

## Overview
This project is a beginner-level Data Engineering ETL pipeline built with Python.

The pipeline extracts user data from a public REST API, transforms nested JSON data into a flat tabular structure, and loads the cleaned data into a CSV file.

---

## Project Objective
The goal of this project is to practice core ETL concepts:

- API data extraction
- JSON parsing
- Nested JSON flattening
- Data transformation
- CSV loading
- Logging
- Project structuring

---

## Data Source
Public API used:

https://fakestoreapi.com/users

The API returns user data in nested JSON format.

Example raw structure:

```json
{
  "id": 1,
  "email": "johnd@mail.com",
  "username": "johnd",
  "name": {
    "firstname": "john",
    "lastname": "doe"
  },
  "address": {
    "city": "kilcoole",
    "street": "new road",
    "number": 7682,
    "zipcode": "12926-3874",
    "geolocation": {
      "lat": "-37.3159",
      "long": "81.1496"
    }
  },
  "phone": "1-570-236-7033"
}
```

---

## ETL Pipeline

### Extract
- Fetches user data from Fake Store API using `requests`
- Saves raw JSON response for reference

Output:

```text
data/raw/users_raw.json
```

---

### Transform
Transforms nested JSON into flat structured tabular data.

Extracted fields:

- id
- email
- username
- firstname
- lastname
- city
- street
- street_number
- zipcode
- latitude
- longitude
- phone

Example transformation:

Nested:

```json
"name": {
  "firstname": "john",
  "lastname": "doe"
}
```

Flattened:

```text
firstname = john
lastname = doe
```

---

### Load
Loads cleaned transformed data into CSV.

Output:

```text
data/cleaned/users_cleaned.csv
```

---

## Project Structure

```text
api_json_etl_project/
│
├── data/
│   ├── raw/
│   │   └── users_raw.json
│   │
│   └── cleaned/
│       └── users_cleaned.csv
│
├── logs/
│   └── etl.log
│
├── main.py
├── README.md
├── .gitignore
```

---

## Technologies Used
- Python
- pandas
- requests
- logging
- json

---

## How to Run

Clone repository:

```bash
git clone <your-repository-url>
```

Move into project:

```bash
cd api_json_etl_project
```

Install dependencies:

```bash
pip install pandas requests
```

Run ETL pipeline:

```bash
python main.py
```

---

## Sample Output

```csv
id,email,username,firstname,lastname,city,street,street_number,zipcode,latitude,longitude,phone
1,john@gmail.com,johnd,john,doe,kilcoole,new road,7682,12926-3874,-37.3159,81.1496,1-570-236-7033
```

---

## Learning Outcomes
This project helped practice:

- working with REST APIs
- handling JSON responses
- flattening nested dictionaries
- ETL pipeline design
- structured logging
- CSV data loading
- beginner data engineering workflow