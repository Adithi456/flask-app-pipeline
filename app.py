from flask import Flask, request, render_template_string

app = Flask(__name__)

# In-memory storage for notes
notes = []

# HTML template
html_template = """
<!doctype html>
<title>Simple Notes App</title>
<h1>Notes</h1>
<form method="POST">
  <input type="text" name="note" placeholder="Enter your note" required>
  <input type="submit" value="Add">
</form>
<ul>
{% for note in notes %}
  <li>{{ note }}</li>
{% endfor %}
</ul>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        note = request.form.get("note")
        if note:
            notes.append(note)
    return render_template_string(html_template, notes=notes)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

