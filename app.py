from flask import Flask, render_template
from views import configure_routes

app = Flask(__name__)
configure_routes(app)

@app.route('/')
def home_page():
    """Главная страница с интерфейсом""" 
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)