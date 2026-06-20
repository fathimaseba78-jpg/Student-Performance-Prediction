import pandas as pd
import matplotlib.pyplot as plt
data = pd.read_csv("dataset.csv")
print(data)
plt.scatter(data["Hours Studied"],data["Exam Score"])
plt.xlabel("Hours Studied")
plt.ylabel("Exam Score")
plt.title("Student Performance Prediction")
plt.savefig("graph.png")
plt.show()