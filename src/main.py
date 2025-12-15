# main.py
from puzzle_generator import generate_puzzle, DIFFICULTY_LEVELS
from tracker import PerformanceTracker
from adaptive_engine import RuleBasedAdaptiveEngine


def choose_initial_difficulty():
    print("Choose starting difficulty:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "2":
        return "Medium"
    elif choice == "3":
        return "Hard"
    else:
        return "Easy"


def main():
    print("=== Math Adventures: Adaptive Learning System ===\n")

    name = input("Enter learner name: ").strip()
    if not name:
        name = "Learner"

    difficulty = choose_initial_difficulty()

    tracker = PerformanceTracker()
    engine = RuleBasedAdaptiveEngine()

    print(f"\nWelcome {name}! Starting at {difficulty} difficulty.")
    print("Type 'quit' anytime to end the session.\n")

    while True:
        question, correct_answer = generate_puzzle(difficulty)

        start_time = tracker.start_timer()
        user_input = input(f"[{difficulty}] {question} ")

        if user_input.lower() in ["quit", "exit"]:
            break

        try:
            user_answer = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.\n")
            continue

        is_correct = (user_answer == correct_answer)
        tracker.record(
            difficulty=difficulty,
            question=question,
            correct=is_correct,
            start_time=start_time,
            user_answer=user_answer
        )

        engine.update(is_correct)

        if is_correct:
            print("Correct!\n")
        else:
            print(f"Incorrect. Correct answer is {correct_answer}\n")

        new_difficulty = engine.next_difficulty(difficulty)
        if new_difficulty != difficulty:
            print(f"➡ Difficulty changed: {difficulty} → {new_difficulty}\n")

        difficulty = new_difficulty

    print("\n=== Session Summary ===")
    summary = tracker.summary()

    if summary:
        print(f"Total Questions: {summary['total']}")
        print(f"Correct Answers: {summary['correct']}")
        print(f"Accuracy: {summary['accuracy'] * 100:.2f}%")
        print(f"Average Time per Question: {summary['avg_time']:.2f} seconds")

    print("\nThank you for using Math Adventures!")


if __name__ == "__main__":
    main()
