class Dialogue:

    def __init__(self, dialogues):
        self.dialogues = dialogues
        self.current_index = 0

    def get_current_dialogue(self):
        if self.is_finished():
            return None

        return self.dialogues[self.current_index]

    def next_dialogue(self):
        if not self.is_finished():
            self.current_index += 1

    def is_finished(self):
        return self.current_index >= len(self.dialogues)

    def reset(self):
        self.current_index = 0