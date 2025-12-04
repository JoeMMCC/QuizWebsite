from flask import Blueprint, render_template, session, redirect, flash
import sqlite3

results_blueprint = Blueprint("results", __name__)

def get_db():
    return sqlite3.connect("database.db", check_same_thread=False)

@results_blueprint.route("/results")
def results():

    #User must be logged in
    if "user_id" not in session:
        flash("You must be logged in to view results.", "error")#remove?
        return redirect("/login")

    user_id = session["user_id"]

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT quiz_name, score, total, timestamp 
        FROM results 
        WHERE user_id = ?
        ORDER BY timestamp DESC
    """, (user_id,))

    result_rows = cursor.fetchall()
    db.close()

    #Convert rows to formatted strings
    results_list = [
        f"{row[0]} | {row[1]}/{row[2]} | {row[3]}"
        for row in result_rows
    ]

    return render_template("results.html", results=results_list, show_single_result=False)
