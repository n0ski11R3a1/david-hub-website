from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)

# Configure where your files are stored (now in /scripts folder)
SCRIPTS_DIR = os.path.join(app.root_path, "scripts")

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/files")
def files():
    # List files in the SCRIPTS_DIR
    try:
        file_list = os.listdir(SCRIPTS_DIR)
    except FileNotFoundError:
        file_list = []
    return render_template("files.html", files=file_list)

@app.route("/files/<path:filename>")
def serve_file(filename):
    # Safely serve files from the SCRIPTS_DIR
    return send_from_directory(SCRIPTS_DIR, filename, as_attachment=True)

@app.route("/about")
def about():
    return render_template("about.html")

@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(debug=True)
