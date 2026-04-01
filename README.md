# Job Position Detection

A machine learning web application that predicts the most suitable job position based on a user's job description, skills, and experience text.

## Features
- Predicts job role from entered text
- Built using Flask and Machine Learning
- Uses a trained pipeline and label encoder
- Simple web interface using HTML and CSS

## Technologies Used
- Python
- Flask
- Scikit-learn
- Joblib
- HTML
- CSS

## Project Structure

```text
job-position-detection/
│
├── app.py
├── requirements.txt
├── models/
│   └── text/
│       ├── job_position_pipeline.pkl
│       └── label_encoder.pkl
├── templates/
│   └── index.html
├── static/
│   └── style.css
How to Run
pip install -r requirements.txt
python app.py

Then open:

http://127.0.0.1:5000
Example Input

“Python, Machine Learning, Data Analysis, SQL, Flask”

Example Output

“Data Scientist”


Paste this in the README and click `Commit changes...`.
