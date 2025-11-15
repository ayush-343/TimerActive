from src.core.session import RealtimeExerciseSession
from src.exercises.pushup import PushUpCounter


def main():
    session = RealtimeExerciseSession(lambda: PushUpCounter(), "Push-up Coach")
    session.run()


if __name__ == "__main__":
    main()
