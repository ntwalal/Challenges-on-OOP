import random
import shutil # to add extra content to the terminal
class Flashcards:
    def __init__(self,question,answer):
        self.question = question
        self.answer = answer
    def show_question(self):
        return self.question #show the question
    #check the user's answer
    def check_answer(self,user_answer):
        return user_answer.strip().lower()==self.answer.strip().lower()
class FlashcardApp:
    def __init__(self):
        self.cards = []
    def addcard(self,question,answer):
        self.cards.append(Flashcards(question,answer))
    def print_card(self,text):
        width = shutil.get_terminal_size().columns
        border = "‖"*width
        print(border)
        print("\n"*1)
        print(text.center(width))
        print("\n"*1)
        print(border)
    def quiz(self):
        score=0
        random.shuffle(self.cards)
        for i,card in enumerate(self.cards):
            self.print_card(f"Question{i+1}:{card.question}")
            user_input=input("\nYour Answer: ")
            if card.check_answer(user_input):
                self.print_card("Correct!")
                score+=1
            else:
                self.print_card(f"Incorrect:( The correct answer was : ,{card.answer}")
        self.print_card(f"Final Score: {score}/{len(self.cards)}")
fcp=FlashcardApp()
fcp.addcard("What is the capital of Namibia","Windhoek")
fcp.addcard("What is 6*8","48")
fcp.addcard("What is the name of the largest desert in Africa","Sahara Desert")
fcp.quiz()