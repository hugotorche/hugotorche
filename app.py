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
    },
    {
        'name': 'Radikan',
        'short': 'Kanji and radicals, a little at a time.',
        'href': 'https://radikan.com',
    },
    {
        'name': 'Rails Veast',
        'short': 'A map of points, with accounts.',
        'href': 'https://rails-veast.fly.dev',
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
