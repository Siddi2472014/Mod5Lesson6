import random
class Fruit_quiz:
    def __init__(self):
        self.fruits={"apple":"red", "banana":"yellow", "orange":"orange", "grape":"purple", "kiwi":"green"}
    def quiz(self):
        while True:
            fruit, colour = random.choice(list(self.fruits.items()))
            answer = input(f"What is the color of {fruit}? ")
            if answer.lower()==colour:
                print("Correct!")
            else:
                print(f"Wrong! The correct answer is {colour}.")
            cont = input("Do you want to continue? {1 to leave, 0 to continue}(enter 0/1): ")
            if cont=="1":
                break
print("Welcome to the fruit quiz!")
a=Fruit_quiz()
a.quiz()