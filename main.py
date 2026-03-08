import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template
from db_session import global_init, create_session
from models import Jobs
from sqlalchemy.orm import joinedload

app = Flask(__name__)
app.config['SECRET_KEY'] = 'yandexlyceum_secret_key'


def main():
    global_init('mars_explorer.db')

    @app.route('/')
    def index():
        session = create_session()
        jobs = session.query(Jobs).options(joinedload(Jobs.user)).all()

        return render_template('index.html', jobs=jobs)

    app.run(port=8080, host='127.0.0.1')


if __name__ == '__main__':
    main()