from flask import Flask, render_template, request, redirect, url_for
from extensions import db
from tickets import Ticket

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'

db.init_app(app)


@app.route("/")
def welcome_page():
    return render_template("welcome_page.html")


@app.route("/create-ticket", methods=["GET", "POST"])
def create_ticket():
  if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        subject = request.form["subject"].strip()
        description = request.form["description"].strip()

        if not name or not email or not subject or not description:
            return render_template(
                "create_ticket.html",
                error="All fields are required.",
                name=name,
                email=email,
                subject=subject,
                description=description
        )

        new_ticket = Ticket(
            name=name,
            email=email,
            subject=subject,
            description=description
        )

        db.session.add(new_ticket)
        db.session.commit()

        return redirect(url_for("ticket_list"))

  return render_template("create_ticket.html")


@app.route("/tickets")
def ticket_list():
    tickets = Ticket.query.all()
    return render_template("ticket_list.html", tickets=tickets)


@app.route("/tickets/<int:ticket_id>")
def ticket_detail(ticket_id):
    ticket = db.get_or_404(Ticket, ticket_id)
    return render_template("ticket_detail.html", ticket=ticket)



@app.route("/tickets/<int:ticket_id>/edit", methods=["GET", "POST"])
def edit_ticket(ticket_id):
    ticket = db.get_or_404(Ticket, ticket_id)

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip()
        subject = request.form["subject"].strip()
        description = request.form["description"].strip()
        status = request.form["status"].strip()

        allowed_statuses = ["Open", "In Progress", "Closed"]

        if not name or not email or not subject or not description:
            return render_template(
                "edit_ticket.html",
                ticket=ticket,
                error="All fields are required."
            )

        if status not in allowed_statuses:
            return render_template(
                "edit_ticket.html",
                ticket=ticket,
                error="Invalid status. Please select Open, In Progress or Closed."
            )

        ticket.name = name
        ticket.email = email
        ticket.subject = subject
        ticket.description = description
        ticket.status = status

        db.session.commit()

        return redirect(url_for("ticket_detail", ticket_id=ticket.id))

    return render_template("edit_ticket.html", ticket=ticket)

@app.route("/api/ticket-count")
def ticket_count():
    status = request.args.get("status", "all")

    if status == "all":
        count = Ticket.query.count()
    else:
        count = Ticket.query.filter_by(status=status).count()

    return {"count": count}

if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
