from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

# Load trained pipeline model
model_path = os.path.join("models", "text", "job_position_pipeline.pkl")
pipeline = joblib.load(model_path)

# Load label encoder
label_encoder_path = os.path.join("models", "text", "label_encoder.pkl")
label_encoder = joblib.load(label_encoder_path)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict_text", methods=["POST"])
def predict_text():
    user_text = request.form["job_description"]

    if not user_text.strip():
        return render_template(
            "index.html",
            prediction_text="Please enter a job description or skills text.",
            entered_text=user_text
        )

    # Predict numeric label
    prediction = pipeline.predict([user_text])[0]

    # Convert number to actual job name
    predicted_job = label_encoder.inverse_transform([prediction])[0]

    return render_template(
        "index.html",
        prediction_text=f"Predicted Job Position: {predicted_job}",
        entered_text=user_text
    )


if __name__ == "__main__":
    app.run(debug=True, port=5002)