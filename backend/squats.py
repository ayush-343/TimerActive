from src.core.session import RealtimeExerciseSession
from src.exercises.squat import SquatCounter


def main():
    session = RealtimeExerciseSession(lambda: SquatCounter(), "Squat Coach")
    session.run()


if __name__ == "__main__":
    main()
