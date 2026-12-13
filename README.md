# BEV-Python-Cleaning-Project

Washington State DOL Electric Vehicle (BEV) Data Cleaning & Storage Pipeline


Overview

An end-to-end Python ETL script designed to ingest, audit, clean, and export a 500,000+ row Electric Vehicle registration dataset (EVCounts2026.csv). The pipeline standardizes raw public data into structured formats ready for SQL querying and business intelligence reporting.

Project Commentary
I chose this CSV to demonstrate data cleaning for larger swaths of data with an initial amount of 500,000 rows, cleaned to 304,000 rows across 16 columns. The project demonstrates my abilities to conduct data cleaning and analysis with Python and SQL. Samples of both the raw data and cleaned data have been given in the files with a maximum of 100 rows due to MB limitations of Github.

Pipeline Architecture

• Data Ingestion: Loads the raw 83.3 MB CSV dataset (EVCounts2026.csv) using pandas.
• Data Cleaning & Standardization:
	• Removes duplicate entries and handles missing or null records.
	• Standardizes column naming conventions and trims whitespace across text fields.
	• Validates and formats numeric and date fields for consistent downstream analysis.
• Multi-Format Export: Writes the processed dataset to both a cleaned flat file (cleaned_EV-Counts2026.csv) and a relational SQLite database (cleaned_data.db).

Repository Contents

• BEVDataCleaning.py — Core Python script executing the cleaning and database export pipeline.
• sample_raw_EVCounts.csv — 100-row sample of the raw input dataset.
• sample_cleaned_EVCounts.csv — 100-row sample of the standardized output dataset.
Note: Because the full raw dataset (83.3 MB), cleaned CSV (76 MB), and SQLite database (73.9 MB) exceed GitHub's 25 MB file size limit, 100-row sample files are provided here to demonstrate the before-and-after schema.
