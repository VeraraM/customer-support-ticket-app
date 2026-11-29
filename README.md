# customer-support-ticket-app
Business Programming group project — Customer Support Ticket Web App
## Collaboration Workflow

- The `main` branch should contain the stable version of the project.
- Each task should be developed in a separate feature branch.
- Branch naming format: `feature/task-name`
- Example: `feature/ticket-list`
- Use meaningful commit messages.
- Changes should be merged into `main` through a Pull Request.
- When possible, another team member should review the Pull Request before merging.

## Install dependencies

```bash
pip install flask
```

## Run

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000/
```

## Structure

```text
customer-support-ticket-app/
├── app.py
├── templates/
│   ├── base.html
│   ├── welcome_page.html
│   ├── create_ticket.html
│   └── ticket_list.html
└── static/
    └── css/
        └── style.css
```

## Current functionality
```text
Welcome page with navigation
Create Ticket form (database connection pending)
Ticket List page with sample data
Shared sidebar and styling
```