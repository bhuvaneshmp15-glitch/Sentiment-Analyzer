import pandas as pd

def load_sentiment_data():
    print("Fetching movie reviews from the internet...")
    
    # This URL points to a clean dataset of IMDb movie reviews (Text + Sentiment Label)
    url = "https://raw.githubusercontent.com/Ankit152/IMDb-Sentiment-Analysis/master/IMDB-Dataset.csv"
    
    # Read the data into a clean table structure (DataFrame)
    df = pd.read_csv(url)
    
    # Let's take just the first 1,000 reviews to keep things fast for our MVP
    df_small = df.head(1000)
    
    print(f"Successfully loaded {len(df_small)} reviews!")
    print("\nHere is what the data looks like:")
    print(df_small.head(3)) # Show the first 3 rows
    
    return df_small

# This tells Python to run our function immediately when we start the script
if __name__ == "__main__":
    load_sentiment_data()