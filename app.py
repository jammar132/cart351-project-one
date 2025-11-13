import os
import re
from flask import Flask, render_template_string

app = Flask(__name__)

BASE_DIR = os.path.dirname(__file__)
PROJ_PATH = os.path.join(BASE_DIR, "proj.py")


def load_docstring():
    try:
        with open(PROJ_PATH, "r", encoding="utf-8") as f:
            src = f.read()
        match = re.search(r'"""(.*?)"""', src, re.S)
        if match:
            return match.group(1).strip()
        return "No docstring found in proj.py."
    except Exception as e:
        return f"Could not load docstring: {e}"


DOCSTRING = load_docstring()

HTML_TEMPLATE = """
<!doctype html>
<html>
  <head>
    <meta charset="utf-8">
    <title>CART 351 – Project 1 (Terminal AQI Arena)</title>
    <style>
      body {
        font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        max-width: 900px;
        margin: 0 auto;
        padding: 24px;
        background: #0f172a;
        color: #e5e7eb;
      }
      h1, h2 {
        color: #fbbf24;
      }
      a {
        color: #38bdf8;
      }
      code {
        background: #020617;
        padding: 2px 4px;
        border-radius: 4px;
        font-size: 0.95em;
      }
      pre {
        background: #020617;
        padding: 12px;
        border-radius: 8px;
        overflow-x: auto;
        font-size: 0.9em;
        line-height: 1.4;
      }
      .card {
        background: #020617;
        padding: 16px;
        border-radius: 12px;
        margin-top: 16px;
        border: 1px solid #1e293b;
      }
      ul {
        margin-left: 1.2rem;
      }
    </style>
  </head>
  <body>
    <h1>CART 351 – Project 1</h1>
    <h2>AQI Arena – Terminal Explorer for the WAQI API</h2>

    <div class="card">
      <h3>About this project</h3>
      <p>This project is designed as an <strong>interactive terminal application</strong>.
      It uses the World Air Quality Index API along with colors, ASCII art, and a menu-based UI
      to explore AQI data, misrepresentation modes, and a FOG MONSTER mini-game.</p>
    </div>

    <div class="card">
      <h3>How to run it locally</h3>
      <p>Clone the repo and run the Python script in your terminal:</p>
      <pre>
git clone https://github.com/jammar132/CART351/tree/main/Project%201;
cd cart351-project-one
pip install -r requirements.txt
python proj.py
      </pre>
      <p>Make sure your terminal supports ANSI colors for the full visual effect.</p>
    </div>

    <div class="card">
      <h3>Project docstring from <code>proj.py</code></h3>
      <pre>{{ doc }}</pre>
    </div>
  </body>
</html>
"""

@app.route("/")
def index():
    # Just render the template with the loaded docstring.
    return render_template_string(HTML_TEMPLATE, doc=DOCSTRING)


if __name__ == "__main__":
    app.run(debug=True)
