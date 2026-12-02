# Job Application Tracker

## Project Overview

The Job Application Tracker is a web application designed to help job seekers organize and manage their job applications in one place.

I chose this project because I am currently applying for jobs and wanted to develop a practical tool that I could use in my own job search. Instead of manually tracking applications across different websites and documents, this application allows users to maintain their application information in one place.

## Original Repository

- Original project: flask-minimal
- Original developer: mfieldhouse
- Original repository: https://github.com/mfieldhouse/flask-minimal
- Improved repository: https://github.com/ParisSafaei/flask-minimal

The original repository provided a minimal Flask starter application with a basic HTML template, CSS, JavaScript, and a single Python file. It did not include job application management or persistent data storage.

## Implemented Improvements

### 1. User Interface and Styling

- Replaced the original starter page with a job application tracker.
- Created a form for entering application information.
- Added a table to display saved applications.
- Improved the appearance using CSS.

### 2. Application Management and Data Storage

- Connected the HTML form to the Flask backend.
- Implemented JSON storage to save application information locally.
- Assigned a unique ID to each application.
- Added validation for required fields.
- Updated the `.gitignore` file to prevent personal application data from being uploaded to GitHub.

### 3. Editing and Deleting Applications

- Added the ability to edit existing applications.
- Created a separate editing page with prefilled information.
- Added the ability to delete applications.
- Added a confirmation message before deletion.

The application supports all four CRUD operations: Create, Read, Update, and Delete.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Jinja2
- JSON
- JavaScript
- Git and GitHub
- Visual Studio Code
- Python unittest

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ParisSafaei/flask-minimal.git
cd flask-minimal
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

For macOS and Linux:

```bash
source .venv/bin/activate
```

For Windows Command Prompt:

```bash
.venv\Scripts\activate.bat
```

### 4. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python -m flask --app app run --port 5001
```

Open the following address in a web browser:

http://127.0.0.1:5001

To stop the application, press Ctrl+C in the terminal.

## How to Use the Application

1. Enter the company name.
2. Enter the job title.
3. Select the application date.
4. Select the application status.
5. Add any additional notes.
6. Click Add Application.
7. Use the Edit button to update an existing application.
8. Use the Delete button to remove an application.

Application statuses include Applied, Interview, Offer, Rejected, and Withdrawn.

## Data Storage

Application information is stored locally in a file named `applications.json`. The file is automatically created when the first application is submitted.

Each application contains:

- Unique application ID
- Company name
- Job title
- Application date
- Application status
- Notes

The JSON file is excluded from Git tracking to protect personal application information. Saved applications remain available after restarting the application.

## Project Structure

```text
flask-minimal/
├── app.py
├── test_app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── index.html
│   └── edit.html
└── static/
    ├── style.css
    └── script.js
```

The local `applications.json` file is generated when an application is saved.

## Testing

Both manual and automated testing were performed.

### Manual Testing

I manually tested the following functionality through the web browser:

- Adding a new application
- Displaying saved applications
- Editing an existing application
- Deleting an application
- Retaining saved information after restarting the application

### Automated Testing

Automated tests were implemented using Python's built-in unittest framework.

| Test | Result |
|---|---|
| Home page loading | Passed |
| Adding an application | Passed |
| JSON data storage | Passed |
| Editing an application | Passed |
| Deleting an application | Passed |
| Required field validation | Passed |
| Invalid application ID handling | Passed |

To run the automated tests:

```bash
python -m unittest test_app -v
```

Test results:

```text
Ran 7 tests in 0.034s

OK
```

All seven automated tests passed successfully. A temporary JSON file is used during testing to prevent changes to actual application data.

## Git and GitHub Workflow

The improvements were developed using separate branches and merged into the main branch through pull requests.

| Branch | Purpose | Pull Request |
|---|---|---|
| feature/job-interface | Interface and styling | #1 |
| feature/job-storage | Application submission and JSON storage | #2 |
| feature/edit-delete | Editing and deleting applications | #3 |
| feature/automated-tests | Automated testing | #4 |

Each improvement was committed and pushed to GitHub before being merged into the main branch.

## Current Limitations

- The application is designed for local, individual use.
- Data is stored in a JSON file rather than a database.
- There is no user authentication.
- Applications must be entered manually.
- The application does not automatically retrieve job postings from external websites.
- Search, filtering, and sorting functionality are not currently available.
- The automated tests do not cover every possible user interaction.

## Future Improvements

Potential future improvements include:

- Adding search and filtering options.
- Sorting applications by date, company, or status.
- Adding salary and job posting URL fields.
- Creating a dashboard to display application statistics.
- Adding reminders for interviews and follow-ups.
- Migrating data storage to SQLite.
- Exploring integration with job search platforms.

## AI Usage and Reflection

I used ChatGPT throughout this project to help me understand the original repository, plan improvements, generate code, troubleshoot errors, and develop automated tests.

ChatGPT provided code for the Flask routes, HTML templates, CSS styling, JSON storage, and automated testing. It also provided step-by-step guidance for using Git and GitHub.

I implemented the changes in Visual Studio Code, ran the application locally, tested the functionality, resolved errors with AI assistance, and managed the feature branches, commits, and pull requests.

One challenge I encountered was a missing HTML template when implementing the editing functionality. I also experienced a port conflict when running Flask and difficulties selecting the correct repository when creating pull requests. Working through these issues helped me better understand the relationship between Flask routes, HTML templates, local development environments, and GitHub repositories.

This project helped me develop a better understanding of CRUD operations, persistent data storage, automated testing, and version control. It also demonstrated how AI can support software development while still requiring human testing, verification, and decision-making.

## Acknowledgments and License

This project is based on the original flask-minimal repository created by mfieldhouse. Credit belongs to the original developer for providing the Flask starter structure.

The original repository identifies its license as the MIT License.

## Author

Paris Safaei

GitHub Repository Improvement Project