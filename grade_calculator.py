def grade(marks):
    try:
        marks = int(marks)

        if marks < 0 or marks > 100:
            print("❌ Invalid input. Enter marks between 0 and 100.")
            return

        print("\n📊 RESULT CARD")
        print("-" * 25)
        print(f"Marks: {marks}")

        if marks >= 90:
            print("Grade: A")
            print("🌟 Excellent! Keep it up!")
        elif marks >= 80:
            print("Grade: B")
            print("👏 Very Good!")
        elif marks >= 70:
            print("Grade: C")
            print("🙂 Good, but you can do better.")
        elif marks >= 60:
            print("Grade: D")
            print("⚠️ Need more practice.")
        else:
            print("Grade: F")
            print("📚 Don't give up. Try again!")

    except ValueError:
        print("❌ Please enter numbers only.")

marks = input("Enter your marks: ")
grade(marks)