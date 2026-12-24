# Phishing Email Detection Model

A Machine Learning-based Phishing Email Detection System developed using Python and Scikit-learn.

## Project Overview

This project detects suspicious phishing emails and classifies email content into two categories:

- **Phishing:** Potentially fraudulent or suspicious emails.
- **Safe:** Emails without detected phishing indicators.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- TF-IDF Vectorization
- Logistic Regression

## Key Features

- Email text analysis
- Suspicious keyword detection
- URL feature extraction
- Email classification
- Model accuracy evaluation
- Confusion matrix visualization

## Project Structure

```text
phishing-email-detection/
├── dataset/
│   └── emails.csv
├── model/
│   └── phishing_model.pkl
├── reports/
│   └── confusion_matrix.png
├── phishing_detector.py
├── requirements.txt
└── README.md
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Execute the Python application:

```bash
python phishing_detector.py
```

Enter the email content when prompted.

The model predicts whether the email is Phishing or Safe.

## Initial Model Evaluation

The initial model achieved 100% accuracy on a six-email test set.

**Note:** The initial dataset contains 30 synthetic sample emails. This result is preliminary and does not demonstrate real-world detection accuracy. Larger independent datasets and further validation are required.

## Expected Outcome

A machine learning application that analyzes email content and identifies potential phishing emails.

## Author

Nivetha C1607

## License

This project is developed for educational and internship purposes.
