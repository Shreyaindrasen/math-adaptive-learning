# adaptive_engine.py

class RuleBasedAdaptiveEngine:
    def __init__(self, window_size=3, up_threshold=0.8, down_threshold=0.4):
        self.window_size = window_size
        self.up_threshold = up_threshold
        self.down_threshold = down_threshold
        self.history = []

    def update(self, correct):
        self.history.append(correct)
        if len(self.history) > self.window_size:
            self.history.pop(0)

    def next_difficulty(self, current):
        levels = ["Easy", "Medium", "Hard"]

        if len(self.history) < self.window_size:
            return current

        accuracy = sum(self.history) / len(self.history)
        index = levels.index(current)

        if accuracy >= self.up_threshold and index < 2:
            return levels[index + 1]
        elif accuracy <= self.down_threshold and index > 0:
            return levels[index - 1]
        else:
            return current
