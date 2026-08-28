from flask import Flask, jsonify, request

books = [
    {"id": 1, "title": "johns incredible pizza", "author": "john"},
    {"id": 2, "title": "miles incredible pizza", "author": "miles"},
    {"id": 3, "title": "tommy incredible pizza", "author": "tommy"}
]

app = Flask(__name__)
@app.route('/')
def home():
    return jsonify({"message":"Welcome to my REST API"})

@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)


@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    for b in books:
        if b['id'] == book_id:
            return jsonify(b)
    return jsonify({"error":"Book not found"}), 404


@app.route('/books/create/<int:book_id>', methods=['POST'])
def create_book(book_id):
    gool = True
    for b in books:
        if b['id'] == book_id:
            gool = False
            
    if gool:
        books.append({"id":book_id, "title":"new book", "author": "newest author"})
        return jsonify(books), 201
    return jsonify({"error":"book with that ID already exists"}), 409

@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()

    if not data or 'title' not in data or 'author' not in data:
        return jsonify({'error': 'title and author req'}), 400
    new_book = {
        'id': len(books) + 1,
        'title': data['title'],
        'author': data['author']
    }

    books.append(new_book)
    return jsonify(new_book), 201

@app.route('/books/<int:book_id>', methods=['PUT'])
def change_book(book_id):
    for b in books:
            if b['id'] == book_id:
                data = request.get_json()
                b['title'] = data.get('title', b['title'])
                b['author'] = data.get('author', b['author'])

                return jsonify(b)
    return jsonify({"error":"Book not found"}), 404

@app.route('/books/<int:book_id>', methods=['DELETE'])
def del_book(book_id):
    for b in books:
        if b['id'] == book_id:
            books.remove(b)
            return jsonify({"message": f"Book {book_id} deleted successfully"})
    return jsonify({"error": "Book not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)