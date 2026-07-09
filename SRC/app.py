from flask import Flask, render_template
import os

app = Flask(__name__, 
            static_folder='static',
            static_url_path='/static',
            template_folder='templates')

print("Current folder:", os.getcwd())
print("Template folder:", app.template_folder)
print("Static folder:", app.static_folder)
print("Template exists:", os.path.exists("templates/index.html"))
print("Static files exist:", os.path.exists("static/assets"))

@app.route("/")
def home():
    return render_template("index.html")

# Serve static files
@app.route('/static/<path:path>')
def serve_static(path):
    return app.send_static_file(path)

if __name__ == "__main__":
    app.run(debug=True)