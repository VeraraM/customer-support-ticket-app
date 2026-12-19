
# Relay - Support Portal

Business Programming Group Project | Group 25

Digital4Business - September 2026

**Selected Option:** Option A - Customer Support Ticket Web App

## Project Overview

Relay is a simple web-based customer support ticket management application.

The application provides a central place for collecting, storing and managing customer support requests.

Instead of managing support requests through separate emails or spreadsheets, users can access ticket information through a single interface.

The project demonstrates how programming, databases and web technologies can support a practical business process.

## Main Functionality

- Welcome page introducing the support service.
- Create customer support tickets.
- Store ticket information in a SQLite database.
- Display all submitted tickets dynamically.
- View individual ticket details.
- Edit existing ticket information.
- Assign a default status of Open to new tickets.
- Update ticket status: Open, In Progress or Closed.
- Validate required fields and supported ticket statuses.
- Validate email format through the HTML form.
- Count all tickets or tickets matching a selected status.
- Retrieve ticket counts using JavaScript without reloading the page.
- Navigate between application pages using a shared sidebar and consistent buttons.
- Handle requests for non-existing tickets with an HTTP 404 response.
- Use shared HTML templates and consistent CSS styling.

The status selector controls the ticket count rather than filtering the ticket table itself.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Backend logic |
| Flask | Web framework and HTTP routing |
| Flask-SQLAlchemy | Integration between Flask and SQLAlchemy |
| SQLAlchemy | Object-relational mapping |
| SQLite | Persistent data storage |
| HTML | Web page structure and forms |
| CSS | User interface styling |
| Jinja2 | Dynamic HTML templates |
| JavaScript | Interactive ticket counter |
| Fetch API | Communication with the backend |
| Git | Version control |
| GitHub | Team collaboration and code review |

## Installation and Setup

### Prerequisites

- Python 3 (tested with Python 3.14.7)
- pip
- Git (if cloning the repository)

### 1. Obtain the project

Clone the repository if you have access:

```bash
git clone https://github.com/VeraraM/customer-support-ticket-app.git
cd customer-support-ticket-app
```

Alternatively, extract the submitted ZIP file and open the project folder in a terminal.

### 2. Create a virtual environment

Using a virtual environment is recommended to keep project dependencies separate.

Windows:

```powershell
py -m venv .venv
```

macOS:

```bash
python3 -m venv .venv
```

### 3. Install dependencies

Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

macOS:

```bash
.venv/bin/python -m pip install -r requirements.txt
```

### 4. Run the application

Windows:

```powershell
.\.venv\Scripts\python.exe app.py
```

macOS:

```bash
.venv/bin/python app.py
```

### 5. Open the application

Open the following address in a web browser:

```text
http://127.0.0.1:5000/
```

To stop the application, press Ctrl+C in the terminal.

## Database

The application uses SQLite with a single Ticket table.

The database and required table are created automatically when the application is started if they do not already exist.

| Field | Data Type | Description |
| --- | --- | --- |
| id | Integer | Unique ticket identifier and primary key |
| name | String | Customer name |
| email | String | Customer email address |
| subject | String | Ticket subject |
| description | Text | Detailed support request |
| status | String | Current ticket status |

The supported ticket statuses are:

- Open - a newly submitted request.
- In Progress - a request currently being addressed.
- Closed - a resolved request.

The default status for a newly created ticket is Open.

The local SQLite database is stored in:

```text
instance/tickets.db
```

Ticket information is stored persistently between application sessions.

## Project Structure

```text
customer-support-ticket-app/
|-- .gitignore
|-- README.md
|-- TESTING.md
|-- requirements.txt
|-- app.py
|-- extensions.py
|-- tickets.py
|-- templates/
|   |-- base.html
|   |-- welcome_page.html
|   |-- create_ticket.html
|   |-- ticket_list.html
|   |-- ticket_detail.html
|   |-- edit_ticket.html
|-- static/
|   |-- css/
|   |   |-- style.css
|   |-- js/
|       |-- ticket_counter.js
|-- instance/
    |-- tickets.db
```

The instance directory and database file are generated locally when the application runs.

## Application Architecture

- app.py contains the Flask routes, application logic and ticket count API.
- extensions.py initializes the SQLAlchemy instance.
- tickets.py defines the Ticket database model.
- templates contains the HTML and Jinja2 templates.
- static/css contains the application stylesheet.
- static/js contains the JavaScript ticket counter.
- SQLite provides persistent storage for ticket information.

### Ticket Counter API

The application provides an API endpoint for retrieving ticket counts:

```text
/api/ticket-count?status=all
```

Supported status values are all, Open, In Progress and Closed.

The endpoint returns a JSON response containing the number of matching tickets.

Example:

```json
{"count": 3}
```

The JavaScript function retrieves this information and updates the counter displayed on the ticket list page.

## Collaboration Workflow

- The main branch contains the integrated version of the project.
- Tasks are developed in separate feature branches.
- Meaningful commit messages are used.
- Changes are integrated into main through pull requests.
- Team members review and test each other's contributions.
- Integration testing and regression testing help verify that combined features work together.

## Testing

Manual functional testing is used to verify the application.

The functional test checklist is available in [TESTING.md](TESTING.md).

The main testing scenarios include:

- Creating a ticket with valid information.
- Rejecting incomplete or invalid form input.
- Displaying the ticket list.
- Viewing individual ticket details.
- Editing ticket information.
- Assigning the default Open status.
- Updating ticket statuses.
- Verifying that saved information persists after restarting the application.
- Handling non-existing tickets with HTTP 404 responses.
- Counting all tickets and tickets by status.
- Checking navigation and form cancellation.
- Verifying the interaction between the frontend, backend and database.

### Installation and Setup Testing

The installation process was tested on Windows using Python 3.14.7 and a clean Python virtual environment.

- Successful installation of dependencies from requirements.txt.
- Dependency compatibility verified using pip check.
- Successful application startup in the virtual environment.
- Automatic SQLite database creation on first launch.
- Successful creation and retrieval of a ticket in a fresh database.
- Data persistence verified after restarting the application.

The fresh database test was performed in an isolated project copy to protect the existing development data.

Installation on macOS has not yet been tested.

## Project Scope and Limitations

Relay is an educational prototype designed to demonstrate basic customer support ticket management.

The following features are outside the current project scope:

- Ticket deletion.
- User authentication and login.
- User roles and permissions.
- Email notifications.
- Follow-up messages and ticket conversations.
- Ticket history and audit logs.
- Advanced search and filtering.
- Pagination.
- Automated testing.
- Advanced reporting and analytics.
- Production deployment.

The application uses basic input validation. More comprehensive server-side validation and improved error handling could be introduced in future versions.

The application is intended for local demonstration and testing rather than production use.

Each local installation uses its own SQLite database. Tickets are not shared or synchronized between separate installations.

## AI Usage

AI tools were used during the project mainly to verify our approach and understanding of the tasks, clarify programming concepts, and support our learning process.

Most of the project, including development, testing, and documentation, was completed independently by the team members.

Any AI-generated suggestions or explanations were reviewed and adapted as needed.

A brief statement outlining this AI usage will be included in the final project report.
