from flask import Flask, request, render_template, redirect, url_for
import pymysql

app = Flask(__name__)

def get_db_connection():
    return pymysql.connect(
        host="localhost",
        user="root",          
        password="Password",  
        database="mysites",
        cursorclass=pymysql.cursors.DictCursor
    )

@app.route("/", methods=["GET", "POST"])
def index():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Insert new record
    if request.method == "POST" and "add" in request.form:
        site_name = request.form["site_name"]
        site_link = request.form["site_link"]
        cursor.execute("INSERT INTO sites (site_name, site_link) VALUES (%s, %s)", (site_name, site_link))
        conn.commit()
        return redirect("/")

    # Handle search
    search_query = request.args.get("search", "")
    if search_query:
        cursor.execute("SELECT * FROM sites WHERE site_name LIKE %s", ("%" + search_query + "%",))
    else:
        cursor.execute("SELECT * FROM sites")

    records = cursor.fetchall()
    conn.close()
    return render_template("index.html", records=records, search_query=search_query)

@app.route("/update/<int:site_id>", methods=["GET", "POST"])
def update(site_id):
    conn = get_db_connection()
    cursor = conn.cursor()

    if request.method == "POST":
        site_name = request.form["site_name"]
        site_link = request.form["site_link"]

        cursor.execute("UPDATE sites SET site_name=%s, site_link=%s WHERE id=%s",
                       (site_name, site_link, site_id))
        conn.commit()
        conn.close()
        return redirect("/")

    cursor.execute("SELECT * FROM sites WHERE id=%s", (site_id,))
    record = cursor.fetchone()
    conn.close()
    return render_template("update.html", record=record)

@app.route("/delete/<int:site_id>")
def delete(site_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM sites WHERE id=%s", (site_id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
