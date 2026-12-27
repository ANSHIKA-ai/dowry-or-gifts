from flask import Flask, render_template, request, jsonify
from database.db import create_connection

app = Flask(__name__)
import os

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/difference")
def difference():
    return render_template("difference.html")

@app.route("/share-story")
def share_story():
    return render_template("share-story.html")
@app.route("/insights")
def insights():
    return render_template("insights.html")

@app.route("/api/insights")
def api_insights():
    connection = create_connection()

    total = connection.execute(
        "SELECT COUNT(*) FROM survey_responses"
    ).fetchone()[0]

    marital_status = connection.execute("""
        SELECT marital_status, COUNT(*)
        FROM survey_responses
        GROUP BY marital_status
    """).fetchall()
    dowry_prevalence = connection.execute("""
    SELECT dowry_prevalence, COUNT(*)
    FROM survey_responses
    GROUP BY dowry_prevalence
""").fetchall()
    expensive_gifts = connection.execute("""
    SELECT expensive_gift_expectations, COUNT(*)
    FROM survey_responses
    GROUP BY expensive_gift_expectations
""").fetchall()
    financial_pressure = connection.execute("""
    SELECT financial_pressure, COUNT(*)
    FROM survey_responses
    GROUP BY financial_pressure
""").fetchall()

    connection.close()

    return jsonify({
    "total_responses": total,
    "marital_status": marital_status,
    "dowry_prevalence": dowry_prevalence,
    "expensive_gifts": expensive_gifts,
    "financial_pressure": financial_pressure
})
@app.route("/submit-survey", methods=["POST"])
def submit_survey():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid survey submission."}), 400

    if data.get("age_group") not in [
        "18–24", "25–30", "31–40", "41–50",
        "Above 50", "Prefer not to say"
    ]:
        return jsonify({
            "error": "Only participants aged 18 or above can participate."
        }), 400

    connection = create_connection()

    connection.execute("""
        INSERT INTO survey_responses (
            marital_status,
            age_group,
            dowry_prevalence,
            gifts_vs_dowry,
            expensive_gift_expectations,
            financial_pressure,
            personal_experience,
            reasons_for_dowry,
            solutions,
            additional_comments,
            response_date
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)
    """, (
        data.get("marital_status"),
        data.get("age_group"),
        data.get("dowry_prevalence"),
        data.get("gifts_vs_dowry"),
        data.get("expensive_gift_expectations"),
        data.get("financial_pressure"),
        data.get("personal_experience"),
        data.get("reasons_for_dowry"),
        data.get("solutions"),
        data.get("additional_comments")
    ))

    connection.commit()
    connection.close()

    return jsonify({"message": "Survey response saved successfully!"})


    return jsonify({"message": "Survey response saved successfully!"})


print(app.url_map)

if __name__ == "__main__":
    app.run(debug=True)