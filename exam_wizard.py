questions = [
    {
        "question": "Explain the process of photosynthesis.",
        "keywords": {
            "photosynthesis": 2,
            "light energy": 1,
            "chemical energy": 1,
            "chloroplasts": 2,
            "chlorophyll": 1,
            "carbon dioxide": 1,
            "water": 1,
            "glucose": 1,
            "oxygen": 1,
            "atp": 1
        }
    },

    {
        "question": "What is Python programming language?",
        "keywords": {
            "python": 2,
            "programming": 1,
            "language": 1,
            "easy": 1,
            "interpreted": 2,
            "object oriented": 2,
            "high level": 1
        }
    },

    {
        "question": "Explain the function of the CPU in a computer.",
        "keywords": {
            "cpu": 2,
            "processor": 2,
            "instructions": 1,
            "calculations": 1,
            "computer": 1,
            "data": 1,
            "brain": 2
        }
    },

    {
        "question": "What is the internet?",
        "keywords": {
            "internet": 2,
            "network": 2,
            "computers": 1,
            "communication": 1,
            "information": 1,
            "worldwide": 2
        }
    },

    {
        "question": "Explain the importance of databases.",
        "keywords": {
            "database": 2,
            "data": 1,
            "storage": 1,
            "organized": 1,
            "retrieval": 2,
            "management": 1,
            "information": 1
        }
    }
]

total_score = 0
max_score = 0

print("WELCOME TO EXAM WIZARD")

for number, item in enumerate(questions, start=1):
    print(f"Question {number}:")
    print(item["question"])

    answer = input("Enter your Answer: ").lower()

    question_score = 0

    for keyword, points in item["keywords"].items():
        max_score += points

        if keyword in answer:
            question_score += points

    total_score += question_score

    print(f"Score for this question: {question_score}")

print(f"Final Score: {total_score}/{max_score}")
print("Thank you for using Exam Wizard!")