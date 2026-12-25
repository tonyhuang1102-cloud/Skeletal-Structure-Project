# CarboCat

Free organic chemistry study tools: a skeletal structure generator, flashcards, a carbocation
study guide, an reaction predictor, and various games that aim to help you solidify orgo concepts!

The site is a [Flask](https://flask.palletsprojects.com/) app. Chemistry is done in Python with
[RDKit](https://www.rdkit.org/).

## How the project is laid out

| Path | What it is |
| --- | --- |
| `app.py` | The web server. Each `@app.route(...)` function is one page. |
| `templates/` | The HTML for each page. `base.html` is the shared header, menu and footer. |
| `static/css/style.css` | All the styling (colours, fonts, the hand-drawn borders). |
| `static/js/flashcards.js` | The flashcard quiz, which runs in the visitor's browser. |
| `static/img/`, `static/fonts/` | Pictures and the CarboCat font. |
| `src/` | The chemistry logic (functional groups, reaction rules, product drawings) and site text (`src/content.py` holds the fun facts and flashcard decks). |
| `studyguide/` | Study guide text, one Markdown file per section. |

Common edits:

* **Add a flashcard or a fun fact:** edit `src/content.py`.
* **Change study guide text:** edit the `.md` files in `studyguide/carbocation/`.
* **Change how something looks:** edit `static/css/style.css`.

## Run it on your computer

You need Python 3.10 or newer. In a terminal, from the project folder:

```bash
# 1. Make a virtual environment (a private folder for this project's packages). Only needed once.
python3 -m venv .venv

# 2. Turn it on. Do this every time you open a new terminal.
source .venv/bin/activate        # Mac / Linux
.venv\Scripts\activate           # Windows

# 3. Install the packages. Only needed once, or when requirements.txt changes.
pip install -r requirements.txt

# 4. Start the site.
flask --app app run --debug
```

Then open <http://127.0.0.1:5000> in your browser. With `--debug`, the site reloads by itself
when you save a file, and shows a helpful error page if something breaks. Press `Ctrl+C` in the
terminal to stop it.

## Put it online with Render

[Render](https://render.com) can host the site for free. The settings it needs are already in
`render.yaml` (how to install and start the site) and `.python-version` (which Python to use).

1. Make sure your latest code is pushed to GitHub on the `main` branch.
2. Sign in to Render with your GitHub account.
3. Click **New +** → **Blueprint**, pick the `skeletal-structure-project` repository and click
   **Apply**. Render reads `render.yaml` and creates a web service called `carbocat`.
4. Wait for the first build to finish (a few minutes, because RDKit is a big package). Your site
   is then live at an address like `https://carbocat.onrender.com`.

After that, every push to `main` redeploys the site automatically.

Good to know:

* On the free plan the site goes to sleep after about 15 minutes with no visitors. The next
  visit wakes it up, which takes 30 to 60 seconds. A paid plan keeps it awake.
* If a deploy fails, open the service in Render and check the **Logs** tab; the error is usually
  near the bottom.
* To use your own domain name, open the service → **Settings** → **Custom Domains**.
