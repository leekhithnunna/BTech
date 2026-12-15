class Question:
    def __init__(self, prompt, answer):
        self.prompt = prompt
        self.answer = answer

def run_quiz(questions):
    score = 0
    for question in questions:
        answer = input(question.prompt)
        if answer.lower() == question.answer.lower():
            score += 1
            print("Correct!")
        else:
            print(f"Incorrect! The correct answer was: {question.answer}")
        print()
    
    print(f"You got {score} out of {len(questions)} correct.")

if __name__ == "__main__":
    question_prompts = [
        "1. What does HTML stand for?\n(a) HyperText Markup Language\n(b) Home Tool Markup Language\n(c) Hyperlinks and Text Markup Language\n\n",
        "2. Who is making the Web standards?\n(a) Mozilla\n(b) Google\n(c) The World Wide Web Consortium\n\n",
        "3. Choose the correct HTML element for the largest heading:\n(a) <head>\n(b) <h1>\n(c) <h6>\n\n",
        "4. What is the correct HTML element for inserting a line break?\n(a) <br>\n(b) <lb>\n(c) <break>\n\n",
        "5. What is the correct HTML for adding a background color?\n(a) <body style='background-color:yellow;'>\n(b) <body bg='yellow'>\n(c) <background>yellow</background>\n\n",
        "6. Which character is used to indicate an end tag?\n(a) /\n(b) *\n(c) <\n\n",
        "7. How can you make a numbered list?\n(a) <dl>\n(b) <ol>\n(c) <ul>\n\n",
        "8. How can you make a bulleted list?\n(a) <ol>\n(b) <list>\n(c) <ul>\n\n",
        "9. What is the correct HTML for making a checkbox?\n(a) <input type='check'>\n(b) <input type='checkbox'>\n(c) <check>\n\n",
        "10. Which property is used to change the background color?\n(a) color\n(b) bgcolor\n(c) background-color\n\n"
    ]

    questions = [
        Question(question_prompts[0], "a"),
        Question(question_prompts[1], "c"),
        Question(question_prompts[2], "b"),
        Question(question_prompts[3], "a"),
        Question(question_prompts[4], "a"),
        Question(question_prompts[5], "a"),
        Question(question_prompts[6], "b"),
        Question(question_prompts[7], "c"),
        Question(question_prompts[8], "b"),
        Question(question_prompts[9], "c")
    ]

    run_quiz(questions)
