import os

from flask import Flask, render_template, send_from_directory

root_dir = os.path.dirname(os.path.abspath(__file__))


template_folder = os.path.join(root_dir, "templates")
static_directory = os.path.join(root_dir, "static")
js_directory = os.path.join(static_directory, "js")
css_directory = os.path.join(static_directory, "css")
images_directory = os.path.join(static_directory, "images")

app = Flask(__name__, template_folder=template_folder)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/static/<path:filename>")
def send_static(filename: str):
    if filename.endswith('.js'):
        return send_from_directory(js_directory, filename)

    elif filename.endswith('.css'):
        return send_from_directory(css_directory, filename)

    elif filename.endswith(('.png', '.gif', '.jpg')):
        return send_from_directory(images_directory, filename)


if __name__ == "__main__":
    app.run()
