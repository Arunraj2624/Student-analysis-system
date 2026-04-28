def average_marks(df):
    return df.mean(numeric_only=True)

def add_total_and_average(df):
    df["Total"] = df[["Math", "Science", "English"]].sum(axis=1)
    df["Average"] = df["Total"] / 3
    return df

def top_students(df, n=3):
    df = add_total_and_average(df)
    return df.sort_values(by="Total", ascending=False).head(n)

def subject_performance(df):
    return df[["Math", "Science", "English"]].mean()

def pass_fail(df):
    df["Result"] = df[["Math", "Science", "English"]].apply(
        lambda x: "Pass" if all(m >= 40 for m in x) else "Fail", axis=1
    )
    return df