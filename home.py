from flask import Flask, render_template, session
from qchoice import qchoice_blueprint
from results import results_blueprint
from lboard import lboard_blueprint
from qcreate import qcreate_blueprint
from quiz import quiz_blueprint
from auth import auth_blueprint
from database import init_db

app = Flask(__name__)
app.secret_key = "supersecretkey"

#Initialize database
init_db()

#Register blueprints
app.register_blueprint(qchoice_blueprint)
app.register_blueprint(results_blueprint)
app.register_blueprint(lboard_blueprint)
app.register_blueprint(qcreate_blueprint)
app.register_blueprint(quiz_blueprint)
app.register_blueprint(auth_blueprint)

@app.route("/")
def home():
    return render_template("home.html")

if __name__ == "__main__":
    app.run(debug=True)
