from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# In-memory storage (later can replace with DB)
jobs = []
job_id_counter = 1

@app.route("/")
def index():
    return render_template("index.html", jobs=jobs)

@app.route("/add", methods=["GET", "POST"])
def add_job():
    global job_id_counter
    if request.method == "POST":
        title = request.form["title"]
        company = request.form["company"]
        location = request.form["location"]

        jobs.append({
            "id": job_id_counter,
            "title": title,
            "company": company,
            "location": location
        })
        job_id_counter += 1
        return redirect(url_for("index"))
    
    return render_template("add_job.html")

@app.route("/edit/<int:job_id>", methods=["GET", "POST"])
def edit_job(job_id):
    job = next((job for job in jobs if job["id"] == job_id), None)
    if not job:
        return "Job not found", 404

    if request.method == "POST":
        job["title"] = request.form["title"]
        job["company"] = request.form["company"]
        job["location"] = request.form["location"]
        return redirect(url_for("index"))

    return render_template("edit_job.html", job=job)

@app.route("/delete/<int:job_id>")
def delete_job(job_id):
    global jobs
    jobs = [job for job in jobs if job["id"] != job_id]
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
