import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Step 1: Create dataset
data = {
    "hours": [1, 2, 3, 4, 5, 6, 7, 8],
    "result": ["fail", "fail", "fail", "pass", "pass", "pass", "pass", "pass"]
}
df = pd.DataFrame(data)
df["result"] = df["result"].map({"fail":0, "pass":1})

# Step 2: Split darrta
X = df[["hours"]]
y = df["result"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

# Step 3: Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Step 4: Evaluate
y_pred = model.predict(X_test)
print("Model Accuracy:", accuracy_score(y_test, y_pred))

# Step 5: Get input from user
hours = float(input("Enter study hours: "))
prediction = model.predict(np.array([[hours]]))[0]

# Step 6: Show result
if prediction == 1:
    print("Result: PASS ✅")
else:
    print("Result: FAIL ❌")
