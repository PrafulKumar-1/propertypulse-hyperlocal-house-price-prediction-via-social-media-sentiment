import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import re
import matplotlib.pyplot as plt

# Download VADER lexicon (only needs to be done once)
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

# Synthetic Data Generation
np.random.seed(42)

# House Features
num_houses = 100
data = {
    'sqft': np.random.randint(800, 2500, num_houses),
    'bedrooms': np.random.randint(1, 5, num_houses),
    'bathrooms': np.random.choice([1, 1.5, 2, 2.5, 3], num_houses),
    'location_quality': np.random.randint(1, 6, num_houses), # 1-5 scale
}
df = pd.DataFrame(data)

# Synthetic Social Media Data (Sentiment)
social_media_posts = [
    "Great neighborhood! Love the schools.",
    "Too much traffic in this area.",
    "Parks are well-maintained and clean.",
    "Construction noise is a real problem.",
    "Safe and friendly community.",
    "High crime rate reported recently.",
    "Excellent access to public transportation.",
    "Limited parking spaces available.",
    "Lots of family-friendly activities.",
    "Not much to do around here."
] * (num_houses // 10)  # Repeat to match house count

# Assign random posts to each house (for simplicity)
df['social_media'] = np.random.choice(social_media_posts, num_houses)

# Sentiment Analysis Function
def analyze_sentiment(text):
    analyzer = SentimentIntensityAnalyzer()
    vs = analyzer.polarity_scores(text)
    return vs['compound']

df['sentiment_score'] = df['social_media'].apply(analyze_sentiment)

# Generate house prices (dependent on features and sentiment)
base_price = 100000
df['price'] = (base_price +
               df['sqft'] * 150 +
               df['bedrooms'] * 10000 +
               df['bathrooms'] * 20000 +
               df['location_quality'] * 15000 +
               df['sentiment_score'] * 5000) + np.random.normal(0, 50000, num_houses)

# Data Preprocessing (Simple Cleaning - removing special characters from text)
def clean_text(text):
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.lower()

df['social_media'] = df['social_media'].apply(clean_text)

# Feature Selection
X = df[['sqft', 'bedrooms', 'bathrooms', 'location_quality', 'sentiment_score']]
y = df['price']

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model Training
model = LinearRegression()
model.fit(X_train, y_train)

# Model Evaluation
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error: {mse}")

# Visualization (Example: Predicted vs. Actual Prices)
plt.scatter(y_test, y_pred)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual Prices vs. Predicted Prices")
plt.show()

# Example Prediction
new_house = pd.DataFrame({
    'sqft': [1500],
    'bedrooms': [3],
    'bathrooms': [2],
    'location_quality': [4],
    'sentiment_score': [0.5]
})

predicted_price = model.predict(new_house)[0]
print(f"Predicted Price for new house: {predicted_price}")