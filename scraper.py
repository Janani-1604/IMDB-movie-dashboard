import logging
import requests
import pandas as pd

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

def run_scraper():
    """
    Scrape IMDb Top 250 movies and return a pandas DataFrame.

    Returns:
        pd.DataFrame: Columns = ['rank', 'title', 'year', 'rating']
    """
    url = "https://www.imdb.com/chart/top/"
    try:
        response = requests.get(url, headers=HEADERS, timeout=30)
        response.raise_for_status()
        tables = pd.read_html(response.text, flavor="html5lib")
        df = tables[0]
        df = df.iloc[:, :4]
        df.columns = ["rank", "title", "year", "rating"]
        df["rank"] = df["rank"].astype(str).str.replace(".", "", regex=False).astype(int)
        df["year"] = df["year"].str.strip("()").astype(int)
        df["rating"] = df["rating"].astype(float)
        logger.info("Scraped %d movies via requests", len(df))
        return df
    except Exception as e:
        logger.warning(f"Requests scrape failed ({e}), falling back to IMDbPY")
        try:
            from imdb import IMDb
            ia = IMDb()
            top250 = ia.get_top250_movies()
            data = []
            for i, movie in enumerate(top250, start=1):
                title = movie.get('title')
                year = movie.get('year') or 0
                rating = movie.get('rating') or 0.0
                data.append({"rank": i, "title": title, "year": year, "rating": rating})
            df = pd.DataFrame(data)
            logger.info("Scraped %d movies via IMDbPY", len(df))
            return df
        except Exception as e2:
            logger.error(f"Fallback IMDbPY also failed: {e2}")
            return pd.DataFrame(columns=["rank", "title", "year", "rating"])
