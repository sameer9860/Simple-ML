# Pass/Fail Classifier (Simple-ML)

A simple machine learning project that predicts whether a student will **Pass** or **Fail** based on their **study hours**. It uses a Logistic Regression model trained on a small, sample dataset.

## ✨ Features

- **Logistic Regression Model**: Implemented using `scikit-learn`.
- **Interactive CLI**: Allows users to input study hours and get real-time predictions.
- **Data Preprocessing**: Handles mapping of categorical labels ("pass"/"fail") to numeric values.
- **Model Evaluation**: Calculates and prints the accuracy of the model on test data.

## 🛠️ Prerequisites

- Python 3.x
- pip (Python package installer)

## 🚀 Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/sameer9860/Simple-ML.git
   cd Machine
   ```

2. **Set up a virtual environment (optional but recommended)**:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 📖 Usage

Run the classifier using the following command:

```bash
python pass_fail_classifier.py
```

After running the script, you will be prompted to enter the number of study hours. The model will then predict the result:

```text
Enter study hours: 5
Result: PASS ✅
```

## 📁 Project Structure

- `pass_fail_classifier.py`: The main Python script containing the dataset, model training, and prediction logic.
- `requirements.txt`: List of Python libraries required to run the project.
- `README.md`: Project documentation (this file).

---

_Created as part of the AI in Education curriculum (Eighth Semester)._
