import os
from dotenv import load_dotenv
import requests

#Load enviroment variables
load_dotenv()

#Get API Key
api_key = os.getenv('NEWS_API_KEY')

if api_key:
    print(f" API key loaded successfully (first 10 chars: {api_key[:10]}...)")
else:
    print(" API key not found! Check your .env file")

#Test API Key
print("\nTesting API connection...")
url= f"https://newsapi.org/v2/top-headlines?country=us&apiKey={'0ca5a3db9d334d32b72e15f967e42e06'}"

try:
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print(f"API connection successful!")
        print(f"Received {data['totalResults']} articles")
        print(f"\nFirst headline: {data['articles'][0]['title']}")
        print(f"\nSecond headline: {data['articles'][1]['title']}")
        print(f"\nThird headline: {data['articles'][2]['title']}")
    else:
        print(f"API returned error: {response.status_code}")
except Exception as e:
    print(f" Connection failed: {e}")
