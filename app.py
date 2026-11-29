from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def welcome_page():
    return render_template("welcome_page.html")


@app.route("/create-ticket", methods=["GET"])
def create_ticket():
    return render_template("create_ticket.html")


@app.route("/tickets")
def ticket_list():
    return render_template("ticket_list.html")


if __name__ == "__main__":
    app.run(debug=True)
