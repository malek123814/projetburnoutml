from flask import Flask, render_template, request
from utils import predict_burnout

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    data = {
        "Choose_your_gender": request.form["gender"],
        "Age": int(request.form["age"]),
        "What_is_your_course": request.form["course"],
        "Your_current_year_of_Study": request.form["year"],
        "What_is_your_CGPA": request.form["cgpa"],
        "Marital_status": request.form["marital"],
        "Do_you_have_Depression": request.form["depression"],
        "Do_you_have_Anxiety": request.form["anxiety"],
        "Do_you_have_Panic_attack": request.form["panic"],
        "Did_you_seek_any_specialist_for_a_treatment": request.form["treatment"]
    }

    result, percentage, message = predict_burnout(data)

    result_class = "high" if result == "Risque élevé de burnout" else "low"

    return render_template(
        "result.html",
        prediction=result,
        percentage=percentage,
        message=message,
        result_class=result_class
    )


if __name__ == "__main__":
    app.run(debug=True)