def average(score1, score2, score3, score4, score5):
    s = (score1 + score2 + score3 + score4 + score5) / 5
    average_score = round(s, 1)
    return average_score
def letter_grade(average_score):
    if average_score >= 90:
        return "A"
    elif average_score >= 75:
        return "B"
    elif average_score >= 60:
        return "C"
    elif average_score >= 45:
        return "D"
    else:
        return"F"
def print_report(name, passing_score=50):
    score1 = int(input("Enter 1st quiz score: "))
    score2 = int(input("Enter 2nd quiz score: "))
    score3 = int(input("Enter 3rd quiz score: "))
    score4 = int(input("Enter 4th quiz score: "))
    score5 = int(input("Enter 5th quiz score: "))
    print("="*33)
    avg_score = average(score1, score2, score3, score4, score5)
    grade = letter_grade(avg_score)
    if grade == "F"  or grade == "D":
        result = "FAIL"
    else:
        result = "PASS"
    p = f"Student  : {name}\nScores   : {score1}, {score2}, {score3}, {score4}, {score5}\nAverage  : {avg_score}\nGrade    : {grade}\nResult   : {result}"
    print(p)
    print("="*33)
    return p
print_report("Nodira Yusupova")