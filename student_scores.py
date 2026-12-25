import requests
import matplotlib.pyplot as plt

url = "https://api.example.com/student-scores"

try:
    response = requests.get(url, timeout=5)
    students = response.json()
except requests.RequestException:
    # using sample data since no live API endpoint was given
    students = [
        {"name": "Arman", "score": 84},
        {"name": "Diya", "score": 92},
        {"name": "Rohan", "score": 70},
        {"name": "Ali", "score": 88},
        {"name": "Zaid", "score": 80}
    ]

names = []
scores = []

for s in students:
    names.append(s["name"])
    scores.append(s["score"])

avg_score = sum(scores) / len(scores)
print(f"Average test score: {avg_score:.2f}")

plt.bar(names, scores, color="steelblue")
plt.axhline(avg_score, color="red", linestyle="--",
            label=f"Average ({avg_score:.2f})")
plt.xlabel("Student", labelpad=15)
plt.ylabel("Score")
plt.ylim(0, 100)
plt.legend()
plt.tight_layout()
plt.savefig("student_scores.png")
plt.show()
