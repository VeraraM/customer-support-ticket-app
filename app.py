from flask import Flask, render_template, request, redirect
from extensions import db
from tickets import Ticket

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'

db.init_app(app)

from tickets import Ticket

@app.route("/")
def welcome_page():
    return render_template("welcome_page.html")


@app.route("/create-ticket", methods=["GET", "POST"])
def create_ticket():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        subject = request.form["subject"]
        description = request.form["description"]

        new_ticket = Ticket(
            name=name,
            email=email,
            subject=subject,
            description=description
        )

        db.session.add(new_ticket)
        db.session.commit()

        return redirect("/tickets")

    return render_template("create_ticket.html")


@app.route("/tickets")
def ticket_list():
    return render_template("ticket_list.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
