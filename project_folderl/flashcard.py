class Flashcard:
    def __init__(self,q:str,a:str):
        self.question= q
        self.answer= a
    def __str__(self):
        return f"Question {self.question}\nAnswer: {self.answer}"
    