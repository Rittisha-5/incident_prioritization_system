from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage
incidents = []

# Priority Calculation
def calculate_priority(urgency, impact, reliability, users):
    user_score = min(users / 1000, 10)  # normalize users
    score = (urgency * 0.4) + (impact * 0.3) + (reliability * 0.2) + (user_score * 0.1)
    return round(score, 2)

def classify_priority(score):
    if score >= 8:
        return "Critical"
    elif score >= 6:
        return "High"
    elif score >= 4:
        return "Medium"
    else:
        return "Low"

# Home Page
@app.route("/")
def index():
    return render_template("index.html")

# Report Incident
@app.route("/report", methods=["GET", "POST"])
def report():
    if request.method == "POST":
        title = request.form["title"]
        source = request.form["source"]
        urgency = int(request.form["urgency"])
        impact = int(request.form["impact"])
        reliability = int(request.form["reliability"])
        users = int(request.form["users"])
        description = request.form["description"]

        # Duplicate check
        for incident in incidents:
            if incident["title"].lower() == title.lower():
                return "⚠ Duplicate Incident Detected!"

        score = calculate_priority(urgency, impact, reliability, users)
        level = classify_priority(score)

        incidents.append({
            "title": title,
            "source": source,
            "urgency": urgency,
            "impact": impact,
            "reliability": reliability,
            "users": users,
            "description": description,
            "score": score,
            "level": level
        })

        return redirect(url_for("dashboard"))

    return render_template("report_incident.html")

# Dashboard
@app.route("/dashboard")
def dashboard():
    sorted_incidents = sorted(incidents, key=lambda x: x["score"], reverse=True)
    return render_template("dashboard.html", incidents=sorted_incidents)

if __name__ == "__main__":
    app.run(debug=True)