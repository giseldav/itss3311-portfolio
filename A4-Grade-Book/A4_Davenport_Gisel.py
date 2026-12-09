# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 4: Student Grade Book Lookup
# Student Name: Gisel Davenport
# Date: 9/19/26
# File: A4_Davenport_Gisel.py
#
# Description:
# Looks up a student in a gradebook dictionary. If found,
# reports stats. If not found, offers to add the student.
# Uses: dictionaries, lists, sum(), len(), max(), sorted()
# =========================================================

gradebook = {
    "Mia":[92, 87, 99],
    "John":[80, 68, 88],
    "Sam": [34, 51, 19],
}
name = input("Enter a student name: ")

if name in gradebook:
    scores = gradebook[name]
    average = sum(scores) / len(scores)
    highest = max(scores)
    above_count = 0
    for s in scores:
        if s > average:
            above_count = above_count + 1
    sorted_scores = sorted(scores, reverse=True)
    print(name,":", scores)
    print(f"Average: {average:.2f}")
    print("Highest:",highest)
    print("Scores Above Average:",above_count)
    print("Sorted (highest to lowest):",sorted_scores)

else:
    print(name,"not found")
    choice = input("Would you like to add this student? (Y/N):")

    if choice.upper() == "Y":
        raw_scores=input("Enter scores separated by commas:")
        scores = []
        # Adds the inputed raw scores to the new scores list as integers
        for x in raw_scores.split(","):
            scores.append(int(x))
        gradebook[name] = scores
        print(name, "has been added!")

        if name in gradebook:
            scores = gradebook[name]
            average = sum(scores) / len(scores)
            highest = max(scores)
            above_count = 0
            for s in scores:
                if s > average:
                    above_count = above_count + 1
            sorted_scores = sorted(scores, reverse=True)
            print(name,":", scores)
            print(f"Average : {average:.2f}")
            print("Highest :",highest)
            print("Scores Above Average:",above_count)
            print("Sorted (highest to lowest):",sorted_scores)