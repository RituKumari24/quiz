import mysql.connector

# connect to the MySQL database
mydb = mysql.connector.connect(
    host="localhost",
    user="user_name",       # your database username
    passwd="password",     # your chosen password
    database="database"    # your database name
)

mycursor = mydb.cursor()

while True:
    print("\n====== QUIZ SOFTWARE ======")
    print("1. Add a Question")
    print("2. Add a Participant")
    print("3. Update Scores")
    print("4. Display Questions")
    print("5. Display Participants")
    print("6. Exit")
    print("===========================")

    choice = int(input("Enter your choice (1-6): "))

    # Option 1: Add a Question
    if choice == 1:
        q_desc = input("Enter the question: ")
        a = input("Option A: ")
        b = input("Option B: ")
        c = input("Option C: ")
        d = input("Option D: ")
        ans = input("Correct Answer (A/B/C/D): ")

        sql = "INSERT INTO questions1 (qno_desc, opt_a, opt_b, opt_c, opt_d, ans) VALUES (%s, %s, %s, %s, %s, %s)"
        values = (q_desc, a, b, c, d, ans)
        mycursor.execute(sql, values)
        mydb.commit()

        print("\n✅ Question added successfully!")

    # Option 2: Add a Participant
    elif choice == 2:
        name = input("Participant Name: ")
        age = int(input("Age Group (number): "))
        city = input("City: ")
        appearances = int(input("No. of Appearances: "))

        sql = "INSERT INTO participants (pname, age_group, city, no_of_appearances_made) VALUES (%s, %s, %s, %s)"
        values = (name, age, city, appearances)
        mycursor.execute(sql, values)
        mydb.commit()

        print("\n✅ Participant added successfully!")

    # Option 3: Update Scores
    elif choice == 3:
        name = input("Participant Name: ")
        score = int(input("Score: "))
        correct = int(input("Total Correct Answers: "))
        wrong = int(input("Total Wrong Answers: "))
        attempted = int(input("Total Attempted Questions: "))

        sql = "INSERT INTO scores (participant_name, scores, total_correct, total_wrong, total_attempted) VALUES (%s, %s, %s, %s, %s)"
        values = (name, score, correct, wrong, attempted)
        mycursor.execute(sql, values)
        mydb.commit()

        print("\n✅ Score updated successfully!")

    # Option 4: Display all Questions (without showing answers)
    elif choice == 4:
        mycursor.execute("SELECT qno_no, qno_desc, opt_a, opt_b, opt_c, opt_d FROM questions1")
        data = mycursor.fetchall()
        print("\n--- All Questions in the Database ---")
        for row in data:
            print(f"\nQ{row[0]}. {row[1]}")
            print(f" A) {row[2]}\n B) {row[3]}\n C) {row[4]}\n D) {row[5]}")
            print("------------------------------------")

    # Option 5: Display Participants with name, place, and score
    elif choice == 5:
        sql = """
        SELECT p.pname, p.city, s.scores
        FROM participants p
        LEFT JOIN scores s ON p.pname = s.participant_name
        """
        mycursor.execute(sql)
        data = mycursor.fetchall()

        print("\n--- Participants and Their Scores ---")
        for row in data:
            name = row[0]
            city = row[1]
            score = row[2] if row[2] is not None else 0
            print(f"👤 {name} | 🏙️ {city} | 🏆 Score: {score}")
        print("------------------------------------")

    # Option 6: Exit
    elif choice == 6:
        print("\n👋 Exiting the quiz system. Goodbye!")
        break

    else:
        print("❌ Invalid choice! Please select a valid option (1-6).")

mydb.close()
