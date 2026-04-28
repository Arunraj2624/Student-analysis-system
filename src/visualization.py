import matplotlib.pyplot as plt
import seaborn as sns

def plot_average_marks(avg_marks):
    plt.figure()
    avg_marks.plot(kind='bar')
    plt.title("Average Marks per Subject")
    plt.ylabel("Marks")
    plt.xlabel("Subjects")
    plt.tight_layout()
    plt.show()

def plot_distribution(df):
    plt.figure()
    sns.histplot(df["Math"], kde=True)
    plt.title("Math Score Distribution")
    plt.tight_layout()
    plt.show()

def plot_total_scores(df):
    plt.figure()
    df["Total"].plot(kind='line', marker='o')
    plt.title("Total Scores of Students")
    plt.ylabel("Total Marks")
    plt.tight_layout()
    plt.show()