from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<h2>Community Help App</h2>
<form method="post">
Area: <input name="area"><br><br>
Problem: <input name="problem"><br><br>
Reports: <input name="reports" type="number"><br><br>
Severity:
<select name="severity">
<option>low</option>
<option>medium</option>
<option>high</option>
</select><br><br>
<button type="submit">Submit</button>
</form>

{% if result %}
<h3>Result:</h3>
<p>{{result}}</p>
{% endif %}
"""

@app.route("/", methods=["GET","POST"])
def home():
    result = None
    if request.method == "POST":
        problem = request.form["problem"]
        severity = request.form["severity"]

        # simple logic (acts like AI)
        if severity == "high" or problem.lower() == "medical":
            priority = "HIGH"
            volunteer = "Medical Volunteer"
        else:
            priority = "LOW"
            volunteer = "General Volunteer"

        result = f"Priority: {priority}, Assigned: {volunteer}"

    return render_template_string(HTML, result=result)

app.run(host="0.0.0.0", port=5000)