from sklearn.tree import DecisionTreeClassifier

# Training data
X = [[30], [40], [50], [60], [70], [80], [90]]
y = ["Fail", "Fail", "Pass", "Pass", "Pass", "Pass", "Pass"]

# Train the model
model = DecisionTreeClassifier()
model.fit(X, y)

# Predict
marks = [[75]]
prediction = model.predict(marks)

print("Result:", prediction[0])
