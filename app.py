import os

from flask import Flask, render_template

app = Flask(__name__)

try:
    app.config['GA_TRACKING_ID'] = os.environ['GA_TRACKING_ID']
except Exception:
    print('Tracking ID not set')

LINKS = [
    {
        'name': 'Log Pose',
        'short': 'A map of the places lived along the way.',
        'href': 'https://log-pose.fly.dev',
        'image': 'images/cards/log-pose.jpg',
        'focus': 'center 42%',
    },
    {
        'name': 'Radikan',
        'short': 'The most common kanji radicals, by level.',
        'href': 'https://radikan.com',
        'image': 'images/cards/radikan.jpg',
        'focus': 'center 22%',
    },
    {
        'name': 'Rails Veast',
        'short': 'A small Rails app for keeping points on a map.',
        'href': 'https://rails-veast.fly.dev',
        'image': 'images/cards/rails-veast.jpg',
        'focus': 'center 46%',
    },
]


@app.route('/')
def index():
    return render_template('home.html', links=LINKS)


@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
