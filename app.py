"""
Free Library - A Flask web application providing free access to books
Uses Open Library API to fetch book data and provides a clean, professional interface
"""

from flask import Flask, render_template, request, jsonify
import requests
import os
from urllib.parse import quote

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'fallback-secret-key')

# Open Library API base URLs
OPENLIBRARY_API_BASE = "https://openlibrary.org"
COVERS_API_BASE = "https://covers.openlibrary.org/b"

def search_books(query, limit=20):
    """
    Search for books using Open Library API
    Returns list of books with title, author, cover, and key
    """
    try:
        # Search API endpoint
        search_url = f"{OPENLIBRARY_API_BASE}/search.json"
        params = {
            'q': query,
            'limit': limit,
            'fields': 'key,title,author_name,cover_i,first_publish_year,subject,isbn,publisher'
        }
        
        response = requests.get(search_url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        books = []
        for doc in data.get('docs', []):
            book = {
                'key': doc.get('key', ''),
                'title': doc.get('title', 'Unknown Title'),
                'authors': doc.get('author_name', ['Unknown Author']),
                'cover_id': doc.get('cover_i'),
                'first_publish_year': doc.get('first_publish_year'),
                'subjects': doc.get('subject', [])[:5],  # Limit to 5 subjects
                'isbn': doc.get('isbn', []),
                'publisher': doc.get('publisher', [])
            }
            
            # Generate cover URL if cover_id exists
            if book['cover_id']:
                book['cover_url'] = f"{COVERS_API_BASE}/id/{book['cover_id']}-M.jpg"
            else:
                book['cover_url'] = None
            
            books.append(book)
        
        return books
    except Exception as e:
        print(f"Error searching books: {e}")
        return []

def get_book_details(book_key):
    """
    Get detailed information about a specific book
    """
    try:
        # Remove leading slash if present
        if book_key.startswith('/'):
            book_key = book_key[1:]
        
        detail_url = f"{OPENLIBRARY_API_BASE}/{book_key}.json"
        response = requests.get(detail_url, timeout=10)
        response.raise_for_status()
        book_data = response.json()
        
        # Get work details if this is an edition
        work_key = None
        if 'works' in book_data and book_data['works']:
            work_key = book_data['works'][0]['key']
            work_url = f"{OPENLIBRARY_API_BASE}{work_key}.json"
            work_response = requests.get(work_url, timeout=10)
            if work_response.status_code == 200:
                work_data = work_response.json()
                book_data.update(work_data)
        
        return book_data
    except Exception as e:
        print(f"Error getting book details: {e}")
        return None

@app.route('/')
def home():
    """Homepage with search functionality"""
    return render_template('index.html')

@app.route('/search')
def search():
    """Search results page"""
    query = request.args.get('q', '')
    if not query:
        return render_template('search.html', books=[], query='')
    
    books = search_books(query)
    return render_template('search.html', books=books, query=query)

@app.route('/api/search')
def api_search():
    """API endpoint for AJAX search requests"""
    query = request.args.get('q', '')
    if not query:
        return jsonify({'books': []})
    
    books = search_books(query, limit=10)
    return jsonify({'books': books})

@app.route('/book/<path:book_key>')
def book_details(book_key):
    """Book details page"""
    book = get_book_details(book_key)
    if not book:
        return render_template('error.html', message="Book not found"), 404
    
    return render_template('book_details.html', book=book)

@app.route('/categories')
def categories():
    """Browse books by categories"""
    # Popular subjects to display as categories
    categories = [
        'Fiction', 'Science Fiction', 'Mystery', 'Romance', 'Biography',
        'History', 'Science', 'Philosophy', 'Poetry', 'Children',
        'Fantasy', 'Horror', 'Adventure', 'Drama', 'Comedy'
    ]
    return render_template('categories.html', categories=categories)

@app.route('/category/<category>')
def category_books(category):
    """Show books in a specific category"""
    books = search_books(f"subject:{category}")
    return render_template('category_books.html', books=books, category=category)

@app.errorhandler(404)
def not_found(error):
    return render_template('error.html', message="Page not found"), 404

@app.errorhandler(500)
def server_error(error):
    return render_template('error.html', message="Server error occurred"), 500

if __name__ == '__main__':
    # Configure for Replit environment
    app.run(host='0.0.0.0', port=5000, debug=True)