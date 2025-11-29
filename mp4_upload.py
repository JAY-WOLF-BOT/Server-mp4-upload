from flask import Flask, request, redirect, url_for, render_template_string, flash
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for flashing messages

# Folder to store uploaded files
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Allowed extensions
ALLOWED_EXTENSIONS = {"mp4"}

# Ensure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

def allowed_file(filename):
    """Check if the file has an allowed extension (.mp4)."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route("/", methods=["GET", "POST"])
def upload_file():
    if request.method == "POST":
        # Check if file part exists
        if "file" not in request.files:
            flash("No file part in request")
            return redirect(request.url)

        file = request.files["file"]

        # If no file selected
        if file.filename == "":
            flash("No file selected")
            return redirect(request.url)

        # Validate extension
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))
            flash("File successfully uploaded!")
            return redirect(url_for("upload_file"))
        else:
            flash("Only .mp4 files are allowed!")
            return redirect(request.url)

    # Simple HTML form
    return render_template_string("""
    <!doctype html>
    <title>Upload MP4 File</title>
    <h1>Upload only MP4 files</h1>
    {% with messages = get_flashed_messages() %}
      {% if messages %}
        <ul>
        {% for message in messages %}
          <li>{{ message }}</li>
        {% endfor %}
        </ul>
      {% endif %}
    {% endwith %}
    <form method=post enctype=multipart/form-data>
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
    """)

if __name__ == "__main__":
    app.run(debug=True)