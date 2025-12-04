from flask import Blueprint, render_template, request, session, redirect, flash
from quizzes import quizzes
from datetime import datetime
import sqlite3

quiz_blueprint = Blueprint("quiz", __name__)

#Helper function to get database connection
def get_db():
    return sqlite3.connect("database.db", check_same_thread=False)


@quiz_blueprint.route("/quiz/<quiz_name>", methods=["GET", "POST"])
def quiz_page(quiz_name):
    if "user_id" not in session:
        flash("You must be logged in to take quizzes.", "error")#remove?
        return redirect("/login")

    quiz = quizzes.get(quiz_name)
    if not quiz:
        return "Quiz not found", 404

    if request.method == "POST":

        questions = quiz["questions"]
        score = 0
        detailed_results = []
        for index, question in enumerate(questions):
            chosen = request.form.get(f"q{index}")
            correct = (chosen == question["answer"])

            if correct:
                score += 1

            detailed_results.append({
                "question": question["question"],
                "chosen": chosen,
                "correct_answer": question["answer"],
                "is_correct": correct
            })

        total = len(questions)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO results (user_id, quiz_name, score, total, timestamp)
            VALUES (?, ?, ?, ?, ?)
        """, (session["user_id"], quiz_name, score, total, timestamp))

        db.commit()
        cursor.execute("""
            SELECT quiz_name, score, total, timestamp
            FROM results
            WHERE user_id = ?
            ORDER BY timestamp DESC
        """, (session["user_id"],))

        rows = cursor.fetchall()

        results_list = [
            f"{r[0]} | {r[1]}/{r[2]} | {r[3]}"
            for r in rows
        ]

        db.close()
        return render_template(
            "results.html",
            quiz_name=quiz_name,
            score=score,
            total=total,
            timestamp=timestamp,
            detailed_results=detailed_results,
            show_single_result=True,
            results=results_list
        )
    return render_template("quiz_take.html", quiz=quiz, quiz_name=quiz_name)
