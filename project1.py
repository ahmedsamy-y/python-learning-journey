score=(float(input("Enter the exam score: ")))
if score >= 95 and score <= 100:
    print("you received A+ grade")
elif score >= 90 and score < 95:
    print("you received A grade")
elif score >= 85 and score < 90:
    print("you received B+ grade")
elif score >= 80 and score < 85:
    print("you received B grade")
elif score >= 75 and score < 80:
    print("you received C+ grade")
elif score >= 70 and score < 75:
    print("you received C grade")
elif score >= 65 and score < 70:
    print("you received D+ grade")
elif score >= 60 and score < 65:
    print("you received D grade")
elif score < 60:
    print("you received F grade")
else:
    print("Invalid score entered. Please enter a valid score between 0 and 100.")