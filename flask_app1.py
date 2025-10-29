import os
from flask import Flask, render_template, send_from_directory, abort

# The Flask application instance is named 'app'
app = Flask(__name__)

# Set the absolute path to the directory where your user files are stored
# os.path.dirname(__file__) resolves to '/home/davidKane/mysite'
SCRIPTS_DIR = os.path.join(os.path.dirname(__file__), 'scripts')

@app.route('/')
def home():
    """Reads the files in the 'scripts' directory and displays them."""
    try:
        # Get a list of all non-hidden files and sort them
        files = [f for f in os.listdir(SCRIPTS_DIR) if not f.startswith('.')]
        files.sort()
    except FileNotFoundError:
        # This shouldn't happen if the directory was just created, but safe coding
        files = []

    # Renders the index.html template, passing the list of files
    return render_template('index.html', files=files)

@app.route('/download/<path:filename>')
def serve_file(filename):
    """Securely serves a file for download/viewing."""
    try:
        # Note: as_attachment=False often allows files (like PDFs) to be viewed in the browser
        return send_from_directory(
            directory=SCRIPTS_DIR,
            path=filename,
            as_attachment=False
        )
    except FileNotFoundError:
        abort(404)
