import pymysql
from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>VulnZon Shop</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background-color: #f8f9fa; font-family: 'Segoe UI', sans-serif; }
        .navbar-brand { font-weight: bold; font-size: 1.5rem; }
        .product-card { transition: transform 0.2s; border: none; border-radius: 10px; }
        .product-card:hover { transform: translateY(-5px); box-shadow: 0 10px 20px rgba(0,0,0,0.1); }
        .price-tag { color: #e74c3c; font-weight: bold; font-size: 1.2rem; }
    </style>
</head>
<body>
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark shadow-sm">
        <div class="container">
            <a class="navbar-brand" href="/">🛒 VulnZon</a>
            <form class="d-flex w-50" action="/search" method="GET">
                <input class="form-control me-2" type="search" name="q" placeholder="Search for laptops, phones..." value="{{ search_query }}" required>
                <button class="btn btn-warning fw-bold" type="submit">Search</button>
            </form>
        </div>
    </nav>

    <div class="container mt-5">
        {% if search_query %}
            <h4 class="mb-4 text-muted">Search results for: <span class="text-dark">{{ search_query }}</span></h4>
        {% else %}
            <h4 class="mb-4 text-muted">Featured Products</h4>
        {% endif %}

        <div class="row">
            {% for p in products %}
            <div class="col-md-4 mb-4">
                <div class="card product-card h-100 shadow-sm">
                    <div class="card-body text-center mt-3">
                        <h1 class="display-1">{{ p.icon }}</h1>
                        <h5 class="card-title mt-3 fw-bold">{{ p.name }}</h5>
                        <p class="card-text text-muted">{{ p.description }}</p>
                    </div>
                    <div class="card-footer bg-white border-0 text-center mb-3">
                        <span class="price-tag">${{ p.price }}</span>
                        <button class="btn btn-outline-dark btn-sm ms-3">Add to Cart</button>
                    </div>
                </div>
            </div>
            {% else %}
            <div class="col-12 text-center mt-5">
                <h5 class="text-danger">No products found. Try a different search!</h5>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

def get_db_connection():
    return pymysql.connect(host='vuln2_db', user='ctf_user', password='ctf_password', db='ctf_db', cursorclass=pymysql.cursors.DictCursor)

@app.route('/')
def index():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM products")
        products = cursor.fetchall()
        conn.close()
        return render_template_string(HTML_TEMPLATE, products=products, search_query="")
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, products=[], search_query="")

@app.route('/search')
def search():
    q = request.args.get('q', '')
    if not q:
        return index()

    query = f"SELECT * FROM products WHERE name LIKE '%{q}%'"
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        products = cursor.fetchall()
        conn.close()
        return render_template_string(HTML_TEMPLATE, products=products, search_query=q)
    except Exception as e:
        return render_template_string(HTML_TEMPLATE, products=[], search_query=q)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)