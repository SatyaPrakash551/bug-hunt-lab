"""Instructor warm-up: CORRECT code used to teach debugger mechanics.

Use it to show breakpoints, step over / into / out, variables, watch,
call stack, conditional breakpoints and logpoints.
"""


def average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)


def grade(score):
    if score >= 90:
        return "A"
    if score >= 75:
        return "B"
    if score >= 50:
        return "C"
    return "F"


def report(students):
    results = {}
    for name, scores in students.items():
        avg = average(scores)
        results[name] = (round(avg, 1), grade(avg))
    return results


if __name__ == "__main__":
    students = {
        "asha": [92, 88, 95],
        "ravi": [60, 72, 81, 77],
        "meena": [40, 45, 52],
        "kiran": [99, 100, 97, 94, 98],
    }
    for name, (avg, g) in report(students).items():
        print(f"{name:6} avg={avg:5} grade={g}")
