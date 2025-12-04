from flask import Blueprint, render_template
import sqlite3

lboard_blueprint = Blueprint("lboard", __name__)

def get_db():
    return sqlite3.connect("database.db", check_same_thread=False)

#List all quizzes that have results
@lboard_blueprint.route("/lboard")
def lboard_list():

    db = get_db()
    cursor = db.cursor()

    cursor.execute("SELECT DISTINCT quiz_name FROM results")
    quizzes = [row[0] for row in cursor.fetchall()]

    db.close()

    return render_template("lboard_list.html", quizzes=quizzes)

#Leaderboard for a specific quiz
@lboard_blueprint.route("/lboard/<quiz_name>")
def leaderboard_quiz(quiz_name):

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT users.username, results.score, results.total
        FROM results
        JOIN users ON users.id = results.user_id
        WHERE results.quiz_name = ?
        ORDER BY results.score DESC
    """, (quiz_name,))

    rows = cursor.fetchall()
    db.close()

    #Format rows for easier template rendering
    leaderboard = [
        {
            "username": r[0],
            "score": r[1],
            "total": r[2]
        }
        for r in rows
    ]

    return render_template("lboard_quiz.html", quiz_name=quiz_name, leaderboard=leaderboard)
