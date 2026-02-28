from flask import Flask, render_template, request
import os
from stable_pencil_draw import generate_sketch

app = Flask(__name__)
UPLOAD_FOLDER = "static"
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files["image"]
        if file:
            input_path = os.path.join("static", "input.jpg")
            output_path = os.path.join("static", "output.png")

            file.save(input_path)

            generate_sketch(input_path, output_path)

            return render_template("index.html", result=True)

    return render_template("index.html", result=False)

if __name__ == "__main__":
    app.run(debug=True)