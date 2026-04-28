from src.data_loader import load_data
from src.analysis import average_marks, top_students, pass_fail

def main():
    df = load_data("data/students.csv")

    if df is None:
        return

    print("\n--- Dataset ---")
    print(df)

    print("\n--- Average Marks ---")
    print(average_marks(df))

    print("\n--- Top Students ---")
    print(top_students(df))

    print("\n--- Pass/Fail Status ---")
    print(pass_fail(df))

if __name__ == "__main__":
    main()