class Memory:
    def __init__(self):
        self.context = []

    def add(self, text):
        self.context.append(text)