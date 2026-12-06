import pandas as pd
from pathlib import Path
from typing import List, Dict


def load_movies(csv_path: Path) -> List[Dict]:
    """Load movies from CSV and return as list of dicts.
    If file does not exist, returns empty list.
    """
    if not csv_path.exists():
        return []
    df = pd.read_csv(csv_path)
    return df.to_dict(orient='records')


def get_movie_by_id(csv_path: Path, movie_id: int) -> Dict | None:
    """Return a single movie dict by its rank (ID)."""
    if not csv_path.exists():
        return None
    df = pd.read_csv(csv_path)
    row = df[df['rank'] == movie_id]
    if row.empty:
        return None
    return row.iloc[0].to_dict()


def get_stats(csv_path: Path) -> Dict:
    """Compute statistics from the movies CSV.
    Returns total count, average rating, highest/lowest rating and titles.
    """
    if not csv_path.exists():
        return {}
    df = pd.read_csv(csv_path)
    total = len(df)
    if df.empty:
        return {
            'total_movies': 0,
            'average_rating': 0,
            'highest_rated_movie': None,
            'highest_rating': None,
            'lowest_rated_movie': None,
            'lowest_rating': None,
        }
    avg_rating = round(df['rating'].mean(), 2)
    highest_row = df.loc[df['rating'].idxmax()]
    lowest_row = df.loc[df['rating'].idxmin()]
    return {
        'total_movies': total,
        'average_rating': avg_rating,
        'highest_rated_movie': highest_row['title'],
        'highest_rating': highest_row['rating'],
        'lowest_rated_movie': lowest_row['title'],
        'lowest_rating': lowest_row['rating'],
    }


def search_movies(csv_path: Path, query: str) -> List[Dict]:
    """Case‑insensitive search by title substring."""
    if not csv_path.exists():
        return []
    df = pd.read_csv(csv_path)
    mask = df['title'].str.contains(query, case=False, na=False)
    results = df[mask]
    return results.to_dict(orient='records')
