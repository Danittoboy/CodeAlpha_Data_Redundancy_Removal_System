Data Redundancy Removal System
Project Overview
The Data Redundancy Removal System is a web-based application developed using Python and Flask. It helps maintain accurate database records by detecting duplicate entries, validating user information, and preventing unnecessary data duplication.
The system provides a simple dashboard for managing and monitoring records.
Project Objectives
Identify duplicate records.
Validate new records before saving.
Prevent duplicate data from entering the database.
Maintain accurate and reliable records.
Reduce unnecessary data redundancy.
Features
Add New Records: Add records using a web form.
Data Validation: Validate names, email addresses, and phone numbers.
Duplicate Detection: Detect exact duplicate records using SHA-256 fingerprints.
Similar Name Detection: Identify similar names for manual review.
Record Management: View and delete stored records.
Dashboard: Display total records, duplicate attempts, and deleted records.
Health Check: Check application availability through the health endpoint.
Technologies Used
Python
Flask
SQLite
HTML
CSS
Docker
Gunicorn
GitHub
Render Cloud Platform
Project Structure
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
Installation and Setup
To run the application locally:
Install Python.
Download or clone the project repository.
Open the project folder in your terminal.
Install the required packages:
pip install -r requirements.txt
Set the SECRET_KEY environment variable in PowerShell:
$env:SECRET_KEY="your-secret-key"
Start the application:
python app.py
Open your browser and visit:
http://127.0.0.1:5000
Cloud Deployment
The application is deployed on Render using Docker.
The deployment uses:
GitHub as the source-code repository.
Docker for application packaging.
Gunicorn as the production application server.
Render for cloud hosting.
The application uses an environment variable called SECRET_KEY for security configuration.
Testing and Results
The deployed application was tested successfully.
Test Result
Saving a new record Passed
Detecting an exact duplicate Passed
Detecting a similar name Passed
Rejecting an invalid email Passed
Deleting an existing record Passed
All five tests produced the expected results during live testing.
Live Application
The application is hosted on Render:
https://codealpha-data-redundancy-removal-system-u5iu.onrender.com
Conclusion
The Data Redundancy Removal System demonstrates how Python, Flask, and SQLite can be used to build a web application that validates information, detects duplicate records, and improves data quality.
The project also demonstrates the use of Docker, GitHub, and cloud deployment through Render.
Internship: CodeAlpha Cloud Computing Internship
Project: Task 1 – Data Redundancy Removal System
