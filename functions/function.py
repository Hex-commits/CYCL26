import math
import pandas as pd
from pathlib import Path

def score_value(true_value, guess_value, max_score=5000, half_error=10):
    """
    true_value : the correct value
    guess_value : the value being checked
    max_score : maximum possible score
    half_error : error where score becomes half of max_score
    """

    # compute difference
    error = abs(guess_value - true_value)

    # decay constant
    k = math.log(2) / half_error

    # score calculation
    score = max_score * math.exp(-k * error)

    return int(score)

def score_row(row):
    """
    Applies the correct scoring rule depending on the question category.
    """

    if row["Category"] == "numerical":
        return score_value(
            float(row["Correct Answer"]),
            float(row["Given Answer"])
        )

    elif row["Category"] == "choice":
        return 2000 if str(row["Given Answer"]) == str(row["Correct Answer"]) else 0

    else:
        return 0


def score_csv(responses_path, questions_path):
    """
    responses_path : CSV with User, Question, Given Answer
    questions_path : CSV with Question, Correct Answer, Category
    """

    responses = pd.read_csv(responses_path)
    questions = pd.read_csv(questions_path)

    df = responses.merge(questions, on="Question", how="left")

    df["Score"] = df.apply(score_row, axis=1)

    return df


def user_ranking(df):
    """
    df : dataframe that already contains the column 'Score'
    """

    ranking = (
        df.groupby("User")
        .agg(
            Participation=("User", "count"),
            Total_Score=("Score", "sum")
        )
        .sort_values("Total_Score", ascending=False)
        .reset_index()
    )

    ranking["Rank"] = ranking["Total_Score"].rank(method="dense", ascending=False).astype(int)

    ranking = ranking.sort_values("Rank")

    return ranking
