from flask import Flask

from db_utils import init_app, init_db
from pages.home import bp as home_bp
from pages.test import bp as test_bp
from pages.result import bp as result_bp
from pages.group import bp as group_bp

# Flask app init
app = Flask(__name__)
app.secret_key = "gaboda_secret"

init_app(app)
init_db()

app.register_blueprint(home_bp)
app.register_blueprint(test_bp)
app.register_blueprint(result_bp)
app.register_blueprint(group_bp)

if __name__ == "__main__":
    # Run on port 5000 with debug enabled
    app.run(port=5000, debug=True)
