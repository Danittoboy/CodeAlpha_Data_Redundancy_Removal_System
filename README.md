# Data Redundancy Removal System

## Project Overview

The Data Redundancy Removal System is a web-based application developed using Python and Flask. It helps maintain accurate database records by detecting duplicate entries, validating user information, and preventing unnecessary data duplication.

The system provides a simple dashboard for managing and monitoring records.

## Project Objectives

- Identify duplicate records.
- Validate new records before saving.
- Prevent duplicate data from entering the database.
- Maintain accurate and reliable records.
- Reduce unnecessary data redundancy.

## Features

- Add new records using a web form.
- Validate names, email addresses, and phone numbers.
- Detect exact duplicate records using SHA-256 fingerprints.
- Identify similar names for manual review.
- Display saved records in a dashboard.
- Delete existing records.
- Track total records, duplicate attempts, and deleted records.
- Health-check endpoint for application availability.

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Gunicorn
- Docker
- GitHub
- Render Cloud Platform

## Project Structure

```text
Data_Redundancy_Removal_System/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

1. Clone or download this repository.
2. Open the project folder in Visual Studio Code.
3. Install the required packages:

```bash
pip install -r requirements.txt
```

4. Set the SECRET_KEY environment variable before running the application.

5. Start the application:

```bash
python app.py
```

6. Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Cloud Deployment

The application is deployed on Render using Docker.

- GitHub is used as the source-code repository.
- Docker is used for application packaging.
- Gunicorn is used as the production application server.
- Render is used for cloud hosting.

## Testing and Results

The application was tested with different records.

- Adding a new record: Passed.
- Detecting an exact duplicate: Passed.
- Detecting a similar name: Passed.
- Rejecting invalid email addresses: Passed.
- Deleting an existing record: Passed.
- Health-check endpoint: Passed.

## Live Application

[Open the deployed application](https://codealpha-data-redundancy-removal-system-us1u.onrender.com)

## Conclusion

The Data Redundancy Removal System demonstrates how Python, Flask, and SQLite can be used to build a web application that validates information, detects duplicate records, and improves data quality.

This project was developed as part of the CodeAlpha Cloud Computing Internship.

**Internship:** CodeAlpha Cloud Computing Internship

**Project:** Task 1 – Data Redundancy Removal System
