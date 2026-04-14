class flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return f"Word: {self.word}, Meaning: {self.meaning}"
flash=[""]
print("Welcome to the flashcard application!")
while True:
    word = input("Enter a word: ")
    meaning = input("Enter the meaning of the word: ")
    flash.append(flashcard(word, meaning))
    cont = input("Do you want to add another flashcard? (enter 0/1)): ")
    if cont=="1":
        break
    
print("\nHere are your flashcards:")
for card in flash[1:]:
    print(card)