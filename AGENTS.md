# Hugotorche — agent guide

Read this file, `BACKLOG.md`, and `FEATURES.md` at the start of a session. The vitrine is the live page at https://hugotorche.fly.dev. A push to `main` deploys it. `README.md` is the GitHub profile text. Do not rewrite it.

## What it is

A Flask page. Six project cards on a white room, three on a row. Hugo Torché stays one line. The sentence beside the name types itself and stays on one line. Cards lift on hover. A click opens a summary of four lines. Open is a pill. Close is a fine circle. The tests that matter are the 13-inch Mac window, at 1440×900 and at 1280×800. The page does not scroll there.

## Stack

Flask, Jinja, Bootstrap 4, jQuery, Inter. `fly.toml` app is `hugotorche`, region `fra`, one shared 1 GB machine, internal port 8080. `.github/workflows/fly-deploy.yml` runs `flyctl deploy --remote-only --ha=false --yes` on a push to `main`. The GitHub secret `FLY_API_TOKEN` is a deploy token for this app only. Do not print it.

## Leave alone

- Branch `old`. It keeps the portfolio from before the vitrine.
- The Log Pose column width. That lives in the log-pose repo and stays 280px on a desktop.
- The Fly app `go-dcg`. Do not wake it to take a card photo. Use the local copy.
- The `ruby-red` repo CI, unless Hugo asks.
- The Ruby Red card photo is Zurich, `images/cards/ruby-red-zurich.png`. The summary stays within four lines.
- The second card is named Radikan. The product and the site stay Radikan.
- The Natale card photo is the Denmark chart screenshot, `images/cards/natale.png`. Traditional local, modern local, and Arabic, 1985 to 2025, top 50, with the country named. Do not redraw it. The photo sits inset on `#0f1411`, so the title, the years, and the figures stay inside the card.
- Raw review text from the Copenhagen archive. The Glassdoor Review card links to the Pages site. Its photo is the pie chart.

Nothing ships without Hugo’s agreement. A shipped change updates `FEATURES.md` and `BACKLOG.md` in the same commit.
