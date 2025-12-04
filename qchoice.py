from flask import Blueprint, render_template
from quizzes import quizzes

qchoice_blueprint = Blueprint("qchoice", __name__)

@qchoice_blueprint.route("/qchoice")
def qchoice():
    return render_template("qchoice.html", quizzes=quizzes)