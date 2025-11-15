from src.core.session import RealtimeExerciseSession
from src.exercises.curl import CurlCounter


def main():
    session = RealtimeExerciseSession(lambda: CurlCounter(), "Dumbbell Curl Coach")
    session.run()


if __name__ == "__main__":
    main()
