from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Главная страница с лампой
@app.route("/", methods=["GET", "POST"])
def home():
    light_on = False
    if request.method == "POST":
        light_on = True
    return render_template("home.html", light_on=light_on)

# ИМТ калькулятор
@app.route("/bmi", methods=["GET", "POST"])
def bmi():
    result = None
    if request.method == "POST":
        try:
            weight = float(request.form["weight"])
            height = float(request.form["height"]) / 100
            bmi_value = round(weight / (height ** 2), 2)
            if bmi_value < 18.5:
                category = "Недостаток веса"
            elif 18.5 <= bmi_value < 25:
                category = "Норма"
            elif 25 <= bmi_value < 30:
                category = "Избыточный вес"
            else:
                category = "Ожирение"
            result = f"Ваш ИМТ: {bmi_value} ({category})"
        except:
            result = "Ошибка ввода данных"
    return render_template("bmi.html", result=result)

# Конвертер системы счисления
@app.route("/convert", methods=["GET", "POST"])
def convert():
    result = None
    if request.method == "POST":
        try:
            number = int(request.form["number"])
            system = request.form["system"]
            if system == "bin":
                result = bin(number)[2:]
            elif system == "oct":
                result = oct(number)[2:]
            elif system == "hex":
                result = hex(number)[2:].upper()
        except:
            result = "Ошибка ввода данных"
    return render_template("convert.html", result=result)

# 404 страница
@app.errorhandler(404)
def page_not_found(e):
    return render_template("404.html"), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000, debug=True)