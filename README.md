<p align="center">
  <a href="https://scrapfly.io/scrapers/linkedin"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-orbweb-night.svg">
    <img src="./assets/cover-orbweb-day.svg" alt="LinkedIn Scraper for Python. Companies, jobs and articles." width="100%">
  </picture></a>
</p>

# LinkedIn Scraper for Python

Companies, jobs and articles with the [Scrapfly Python SDK](https://github.com/scrapfly/python-scrapfly). [Read the guide](https://scrapfly.io/blog/posts/how-to-scrape-linkedin).

[Source and contributions](https://github.com/scrapfly/scrapfly-scrapers/tree/main/linkedin-scraper) · [Test results](https://github.com/scrapfly/scrapfly-scrapers/blob/ci-status/status/linkedin-scraper.md) · [License](LICENSE)

## Inspect the example offline

Run these commands with Python 3.12 or later from the repository root. The preview reads the code without importing the scraper or making requests. The tests check the example calls and parameter names below against the functions used by [run.py](run.py).

```sh
python preview.py
python -m unittest -v test_preview
```

| Function in [linkedin.py](linkedin.py) | Parameters |
|---|---|
| `scrape_articles` | `urls` |
| `scrape_company` | `urls` |
| `scrape_job_search` | `keyword`, `location`, `max_pages` |
| `scrape_jobs` | `urls` |
| `scrape_profile` | `urls` |

## Run with Scrapfly

Review the inputs in [run.py](run.py) first. Adjust the examples and any page limits for your use case. The live example can make multiple requests and consume [API credits](https://scrapfly.io/pricing). Use only data you have permission to collect.

Install [Poetry](https://python-poetry.org/) and set `SCRAPFLY_KEY` in your shell using your [dashboard key](https://scrapfly.io/dashboard). Keep it out of source control.

```sh
poetry install --no-root
poetry run python run.py
```

Check the local `results/` directory for output. Rerunning can overwrite previous files. If you see `KeyError: 'SCRAPFLY_KEY'`, set the variable in the same shell that runs Poetry. If a parser stops returning data, check the upstream test results before retrying.

## Maintenance

[UPSTREAM](UPSTREAM) records the source revision, split commit and tree. Submit changes to [the collection](https://github.com/scrapfly/scrapfly-scrapers/tree/main/linkedin-scraper). [Report an issue](https://github.com/scrapfly/scrapfly-scrapers/issues/new) without sharing credentials or private data.
