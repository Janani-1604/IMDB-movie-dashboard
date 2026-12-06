import os
from flask import Flask, jsonify, send_file, request, abort
from flask_cors import CORS
from pathlib import Path

from scraper import run_scraper
from data_processor import load_movies, get_stats, search_movies, get_movie_by_id
from config import Config

app = Flask(__name__)
# Allow CORS only from the frontend development server
CORS(app, resources={r"/api/*": {"origins": Config.FRONTEND_URL}})

DATA_DIR = Path(__file__).parent / "data"
CSV_PATH = DATA_DIR / "movies.csv"

@app.route('/api/movies', methods=['GET'])
def api_get_movies():
    movies = load_movies(CSV_PATH)
    return jsonify(movies)

@app.route('/api/movies/<int:movie_id>', methods=['GET'])
def api_get_movie(movie_id):
    movie = get_movie_by_id(CSV_PATH, movie_id)
    if not movie:
        abort(404, description="Movie not found")
    return jsonify(movie)

@app.route('/api/stats', methods=['GET'])
def api_get_stats():
    stats = get_stats(CSV_PATH)
    return jsonify(stats)

@app.route('/api/search', methods=['GET'])
def api_search():
    query = request.args.get('q', '')
    results = search_movies(CSV_PATH, query)
    return jsonify(results)

@app.route('/api/scrape', methods=['POST'])
def api_scrape():
    try:
        df = run_scraper()
        # Ensure data directory exists
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        df.to_csv(CSV_PATH, index=False)
        return jsonify({"status": "success", "message": "Scraping completed"})
    except Exception as e:
        app.logger.exception("Scraping failed")
        return jsonify({"status": "error", "message": str(e)}), 500

@app.route('/api/download', methods=['GET'])
def api_download():
    if not CSV_PATH.exists():
        abort(404, description="CSV file not found")
    return send_file(CSV_PATH, as_attachment=True, download_name="movies.csv")

if __name__ == "__main__":
    # Use host 0.0.0.0 for Docker compatibility, port from env or default 5000
    app.run(host='0.0.0.0', port=Config.PORT, debug=True)
