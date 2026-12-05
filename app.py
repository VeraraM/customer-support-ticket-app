from flask import Flask, render_template
from extensions import db
from tickets import Ticket

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tickets.db'

db.init_app(app)


@app.route("/")
def welcome_page():
    return render_template("welcome_page.html")


@app.route("/create-ticket", methods=["GET"])
def create_ticket():
    return render_template("create_ticket.html")


@app.route("/tickets")
def ticket_list():
    tickets = Ticket.query.all()
    return render_template("ticket_list.html", tickets=tickets)


@app.route("/tickets/<int:ticket_id>")
def ticket_detail(ticket_id):
    ticket = db.get_or_404(Ticket, ticket_id)
    return render_template("ticket_detail.html", ticket=ticket)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)
