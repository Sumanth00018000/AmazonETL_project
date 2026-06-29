# AmazonETL_project
# Amazon ETL Project

## Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python, Pandas, MySQL, SQLAlchemy, Git, and GitHub. The project extracts Amazon product review data from a CSV file, performs data cleaning and transformation, and loads both raw and cleaned datasets into MySQL.

---

## Technologies Used

* Python
* Pandas
* MySQL
* SQLAlchemy
* PyMySQL
* Git
* GitHub

---

## Project Structure

```
AmazonETL_project/
│
├── data/
│   ├── raw/
│   │   └── amazon.csv
│   └── cleaned/
│       └── amazon_cleaned.csv
│
├── scripts/
│   ├── upload_raw_data.py
│   ├── eda.py
│   ├── clean_data.py
│   └── upload_cleaned_data.py
│
├── notebooks/
├── sql/
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

---

## ETL Workflow

### 1. Extract

* Read the Amazon dataset using Pandas.
* Store the raw CSV in the `data/raw` folder.

### 2. Load (Raw Data)

* Upload the raw dataset to MySQL.
* Create the `amazon_raw` table.

### 3. Exploratory Data Analysis (EDA)

* Inspect dataset structure
* Check missing values
* Check duplicate records
* Analyze data types
* Explore unique values

### 4. Transform (Data Cleaning)

* Handle missing values
* Convert prices to numeric values
* Convert ratings and percentages to numeric data types
* Save the cleaned dataset

### 5. Load (Cleaned Data)

* Upload the cleaned dataset to MySQL.
* Create the `amazon_cleaned` table.

---

## Skills Demonstrated

* Data Extraction
* Data Cleaning
* Exploratory Data Analysis
* SQL Integration
* ETL Pipeline Development
* Version Control using Git and GitHub

---

## Future Improvements

* Build a Retrieval-Augmented Generation (RAG) chatbot.
* Store embeddings in a vector database.
* Develop a Streamlit web application.
* Integrate an LLM for question answering.

