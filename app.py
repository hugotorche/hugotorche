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
        'short': 'A watercolor map of the places lived along the way. The route and the stops sit beside it. Five countries and ten years so far, and the next point still ahead. The journey stays open.',
        'href': 'https://log-pose.fly.dev',
        'image': 'images/cards/log-pose.jpg',
        'focus': 'center',
    },
    {
        'name': 'Radikan',
        'short': 'The kanji radicals you meet most often, grouped by level. Open one, and you get the words it shows up in. N5 through N1, each with a reading and a short sense.',
        'href': 'https://radikan.com',
        'image': 'images/cards/radikan.png',
        'focus': 'center',
        'fit': 'contain',
    },
    {
        'name': 'Ruby Red',
        'short': 'A few places in one small town, the ones you would send a friend. A note and a pin. For where people turn over and a good spot is hard to find.',
        'href': 'https://ruby-red.fly.dev',
        'image': 'images/cards/ruby-red-zurich.png',
        'focus': 'center',
    },
    {
        'name': 'Go DCG',
        'short': 'Past papers for the French accounting diploma, from 2008 to 2026. Each subject is split by theme, so one idea can be revised across the years. All thirteen units.',
        'href': 'https://go-dcg.fly.dev',
        'image': 'images/cards/go-dcg.jpg',
        'focus': 'center',
        'fit': 'contain',
    },
    {
        'name': 'Glassdoor Review',
        'short': 'Employee reviews of six Danish companies, from a semester in Copenhagen. The words name the company, not the star rating. Lego, Novo Nordisk, and Maersk come out ahead.',
        'href': 'https://hugotorche.github.io/copenhagenbs-projects/',
        'image': 'images/cards/glassdoor.jpg',
        'focus': 'center',
    },
    {
        'name': 'Natale',
        'short': 'How the names given at birth change, one country at a time. A map, a ranking, and the mix of the stock. Twenty-nine registers, from France in 1900 to the United States in 1880.',
        'href': 'https://hugotorche.github.io/natale/',
        'image': 'images/cards/natale.png',
        'focus': 'center',
        'frame': True,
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
