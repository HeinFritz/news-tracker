# News Tracker Pipeline

A data engineering project that fetches daily news headlines and stores them in a database.

## Setup

1. Clone this repository
2. Create virtual environment: `python3 -m venv venv`
3. Activate it: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Create `.env` file with your NewsAPI key:
```
   NEWS_API_KEY=your_key_here
```
6. Run: `python pipeline.py`

## Project Structure

- `pipeline.py` - Main ETL pipeline
- `config.py` - Configuration settings
- `analyze_news.py` - Data analysis queries
- `logs/` - Log files
