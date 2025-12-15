# tracker.py
import time
import statistics

class PerformanceTracker:
    def __init__(self):
        self.logs = []

    def start_timer(self):
        return time.time()

    def record(self, difficulty, question, correct, start_time, user_answer):
        end_time = time.time()
        self.logs.append({
            "difficulty": difficulty,
            "question": question,
            "correct": correct,
            "time_taken": end_time - start_time,
            "user_answer": user_answer
        })

    def summary(self):
        if not self.logs:
            return None

        total = len(self.logs)
        correct = sum(1 for l in self.logs if l["correct"])
        times = [l["time_taken"] for l in self.logs]

        return {
            "total": total,
            "correct": correct,
            "accuracy": correct / total,
            "avg_time": statistics.mean(times),
            "logs": self.logs
        }
