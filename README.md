
# Relay - Support Portal

Business Programming Group Project | Group 25

Digital4Business - September 2026

**Selected Option:** Option A - Customer Support Ticket Web App

## Project Overview

Relay is a simple web-based customer support ticket management application.

The application provides a central place for collecting, storing and managing customer support requests.

Instead of managing support requests through separate emails or spreadsheets, users can access ticket information through a single interface.

The project demonstrates how programming, databases and web technologies can support a practical business process.

## Current Functionality

- Welcome page introducing the support service.
- Create customer support tickets.
- Store ticket information in a SQLite database.
- Display all submitted tickets dynamically.
- View individual ticket details.
- Assign a default status of Open to new tickets.
- Navigate between the main application pages.
- Handle requests for non-existing tickets with an HTTP 404 response.
- Use shared HTML templates and consistent CSS styling.

## Planned Functionality

- Edit existing ticket information.
- Update ticket status.
- Ticket counter and status filtering using JavaScript.
- Final navigation and user interface improvements.

## Technology Stack

| Technology | Purpose |
| --- | --- |
| Python | Backend logic |
| Flask | Web framework and HTTP routing |
| Flask-SQLAlchemy | Database interaction |
| SQLite | Persistent data storage |
| HTML | Web page structure |
| CSS | User interface styling |
| Jinja2 | Dynamic HTML templates |
| JavaScript | Planned client-side interaction |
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

### 2. Install dependencies

Windows:

```powershell
py -m pip install -r requirements.txt
```

macOS:

```bash
python3 -m pip install -r requirements.txt
```

Using a separate Python virtual environment is recommended.

### 3. Run the application

Windows:

```powershell
py app.py
```

macOS:

```bash
python3 app.py
```

### 4. Open the application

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

The default status for a newly created ticket is Open.

The local SQLite database is stored in:

```text
instance/tickets.db
```

Ticket information is stored persistently between application sessions.

## Project Structure

```text
customer-support-ticket-app/
|-- app.py
|-- extensions.py
|-- tickets.py
|-- README.md
|-- templates/
|   |-- base.html
|   |-- welcome_page.html
|   |-- create_ticket.html
|   |-- ticket_list.html
|   |-- ticket_detail.html
|-- static/
|   |-- css/
|       |-- style.css
|-- instance/
    |-- tickets.db
```

The instance directory and database file are generated locally when the application runs.

## Application Architecture

- app.py contains the Flask routes and application logic.
- extensions.py initializes the SQLAlchemy instance.
- tickets.py defines the Ticket database model.
- templates contains the HTML and Jinja2 templates.
- static contains CSS and other static resources.
- SQLite provides persistent storage for ticket information.

## Collaboration Workflow

- The main branch contains the stable version of the project.
- Each task is developed in a separate feature branch.
- Branch naming follows the feature/task-name format.
- Meaningful commit messages are used.
- Changes are integrated into main through Pull Requests.
- Team members review and test each other's contributions.
- Integration testing is performed before merging features.

## Testing

The application is tested locally during development.

Testing completed so far includes:

- Creating a new ticket.
- Saving ticket information to SQLite.
- Retrieving multiple tickets from the database.
- Displaying an empty ticket list.
- Opening individual ticket detail pages.
- Returning from ticket details to the ticket list.
- Opening newly created tickets.
- Handling non-existing tickets with HTTP 404 responses.
- Integration between ticket creation, ticket list and ticket detail functionality.

Additional testing will be completed after the remaining features are integrated.

### Installation and Setup Testing

The installation process was tested on Windows using Python 3.14.7
and a clean Python virtual environment.

- Successful installation of dependencies from requirements.txt.
- Dependency compatibility verified using pip check.
- Successful application startup in the virtual environment.
- Automatic SQLite database creation on first launch.
- Successful creation and retrieval of a ticket in a fresh database.
- Data persistence verified after restarting the application.

The fresh database test was performed in an isolated project copy
to protect the existing development data.

Installation on macOS has not yet been tested.

## Project Scope and Limitations

Relay is an educational prototype designed to demonstrate basic customer support ticket management.

The following features are outside the project scope:

- Ticket deletion.
- User authentication and login.
- User roles and permissions.
- Follow-up messages and ticket conversations.
- Ticket history and audit logs.
- Advanced reporting and analytics.
- Production deployment.

The application is intended for local demonstration and testing rather than production use.

## AI Usage

AI tools were used very rarely during the project, mainly for small tasks and technical help.

Most of the project, including development, testing, and documentation, was done independently by the team members.

Any AI suggestions were checked and changed if needed.

A short statement about AI use will be included in the final project report.
