Questions= ("Who is the prime minister of India?",
            "How many elements are there in the periodic table?",
            "Who is the richest person in the world?",
            "Who is known as the father of computer?",)


options = (("A) Manmohan Singh", "B) Mahatma Gandhi", "C) Indira Gandhi", "D) Narendra Modi"),
           ("A) 117", "B) 118", "C) 119", "D) 116"),
           ("A) Bill Gates", "B) Elon Musk", "C) Jeff Bezos", "D) Mukesh Ambani"),
           ("A) Charles Babbage", "B) Nikola Tesla", "C) Albert Einstein", "D) Virat Kohli"))


answers=["D","B","B","A"]

test=["A","B","C","D"]

score=0


for question,option,correct in zip(Questions,options,answers):
    print("-----------------------")
    print(question)
    for opt in option:
        print(opt)
    ans=input("Enter the correct option: ").strip().upper()
    while ans not in test:
        print("This option is not available")
        ans=input("Enter the correct option: ").strip().upper()

    if ans == correct:
        print("Correct answer✅")
        score=score+1

    else:
        print("Wrong answer❌")
        print(f"The correct answer is:{correct}")


print(f"Your score is {score}/{len(Questions)}")






