from flask import Blueprint, render_template

qcreate_blueprint = Blueprint("qcreate", __name__)

@qcreate_blueprint.route("/qcreate")
def qcreate():
    return render_template("qcreate.html")