from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)

# Create database
def init_db():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS beds (count INTEGER)")
    c.execute("SELECT * FROM beds")
    if c.fetchone() is None:
        c.execute("INSERT INTO beds VALUES (8)")
    conn.commit()
    conn.close()

init_db()

def get_beds():
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("SELECT count FROM beds")
    beds = c.fetchone()[0]
    conn.close()
    return beds

def update_beds(value):
    conn = sqlite3.connect("hospital.db")
    c = conn.cursor()
    c.execute("UPDATE beds SET count=?", (value,))
    conn.commit()
    conn.close()

@app.route("/", methods=["GET", "POST"])
def home():
    beds = get_beds()

    if request.method == "POST":
        action = request.form.get("action")

        if action == "admit" and beds > 0:
            beds -= 1
            update_beds(beds)

        elif action == "discharge" and beds < 8:
            beds += 1
            update_beds(beds)

        return redirect("/")

    return render_template_string("""
    <h1>🏥 Hospital System</h1>
    <h2>Available Beds: {{beds}}</h2>
    <form method="post">
        <button name="action" value="admit">Admit</button>
        <button name="action" value="discharge">Discharge</button>
    </form>
    """, beds=beds)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=10000)