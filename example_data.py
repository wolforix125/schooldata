student = ["John", "Mike", "Sarah"]

scores = {
    "John": 100,
    "Mike": 250,
    "Sarah": 175
}

def get_student(name):
    return scores.get(name, 0)