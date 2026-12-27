# from src.data.load_data import load_data
# from src.data.preprocess import create_sentiment

# df = load_data("data/raw/Reviews.csv")

# # print(df.head())
# # print(df.columns)

# df["sentiment"] = df["reviews.text"].apply(create_sentiment)
 
# print(df[["reviews.text","sentiment"]].tail())


# from src.data.preprocess import clean_text
 
# sample = """
# This product is AMAZING!!!
# I bought 2 units.
# """
 
# print(clean_text(sample))


from src.data.process_dataset import process_dataset
 
process_dataset()


