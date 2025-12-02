from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

# Cargar datos del creador
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

@app.route("/")
def index():
    return render_template("index.html", data=data)

@app.route("/contact", methods=["POST"])
def contact():
    nombre = request.form["nombre"]
    email = request.form["email"]
    mensaje = request.form["mensaje"]

    print("Nuevo mensaje recibido:")
    print(nombre, email, mensaje)

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)