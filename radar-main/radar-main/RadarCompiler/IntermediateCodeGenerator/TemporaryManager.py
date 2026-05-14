class TemporaryManager:

    def __init__(self):

        self.counter = 1


    def generateTemporary(self):

        temporary = f"t{self.counter}"

        self.counter += 1

        return temporary