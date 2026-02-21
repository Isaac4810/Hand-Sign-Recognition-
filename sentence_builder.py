class SentenceBuilder:

    def __init__(self):

        self.current_word = ""

        self.sentence = ""

    def add_letter(self, letter):

        if letter == "SPACE":

            self.sentence += self.current_word + " "

            self.current_word = ""

        elif letter == "CLEAR":

            self.current_word = ""

            self.sentence = ""

        else:

            self.current_word += letter

        return self.current_word, self.sentence