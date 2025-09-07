from flask import Flask, render_template, request
from app.chatbot import get_response
from app.context import update_context

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def chat():
    response = ""
    user_input = ""
    company = "apple"
    year = "2023"

    if request.method == "POST":
        user_input = request.form.get("user_input", "")
        company = request.form.get("company", "apple").strip().lower()
        year = request.form.get("year", "2023").strip()

        update_context("default", "company", company)
        update_context("default", "year", int(year))

        if user_input:
            response = get_response(user_input)

    return render_template("index.html", response=response, user_input=user_input, company=company, year=year)

if __name__ == "__main__":
    app.run(debug=True)
