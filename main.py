from functions.function import score_csv, user_ranking

df = score_csv("data_test/responses.csv",
                "data_test/questions.csv")

ranking = user_ranking(df)

print(ranking)
