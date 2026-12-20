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
        'short': 'A watercolor map of the places lived along the way. The route, the stops, and how long the journey has been sit beside it. Five countries and ten years so far, and the next point still ahead.',
        'href': 'https://log-pose.fly.dev',
        'image': 'images/cards/log-pose.jpg',
        'focus': 'center',
    },
    {
        'name': 'Radikan',
        'short': 'The kanji radicals you meet most often, grouped by level. Open one, and you get the words it shows up in. N5 through N1, each radical with a reading and a short sense.',
        'href': 'https://radikan.com',
        'image': 'images/cards/radikan.png',
        'focus': 'center',
        'fit': 'contain',
    },
    {
        'name': 'Rails Veast',
        'short': 'A small Rails app for keeping points on a map. Sign in, drop a place, and find it again later. Ruby on Rails, and a point for every place you mean to come back to.',
        'href': 'https://rails-veast.fly.dev',
        'image': 'images/cards/rails-veast.jpg',
        'focus': 'left center',
    },
    {
        'name': 'Go DCG',
        'short': 'Past papers for the French accounting diploma, from 2008 to 2026. Each subject is split by theme, so one idea can be revised across the years. All thirteen units, on the chapters the exam keeps coming back to.',
        'href': 'https://go-dcg.fly.dev',
        'image': 'images/cards/go-dcg.jpg',
        'focus': 'center',
    },
    {
        'name': 'Glassdoor Review',
        'short': 'Employee reviews of six Danish companies, from a semester at Copenhagen Business School. The words point to the company. They do not point to the star rating. Lego, Novo Nordisk, and Maersk come out ahead.',
        'href': 'https://hugotorche.github.io/copenhagenbs-projects/',
        'image': 'images/cards/glassdoor.jpg',
        'focus': 'center',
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
