<p align="center">
  <a href="https://scrapfly.io/scrapers/linkedin"><picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/cover-orbweb-night.svg">
    <img src="./assets/cover-orbweb-day.svg" alt="LinkedIn Scraper for Python. Companies, jobs and articles." width="100%">
  </picture></a>
</p>

# LinkedIn Scraper for Python

Start with `scrape_job_search` to find openings by keyword. Use `scrape_jobs` for the listing URLs and `scrape_company` for the employers.

[Extracted fields](#extracted-fields) · [Guide](https://scrapfly.io/blog/posts/how-to-scrape-linkedin) · [Python SDK](https://github.com/scrapfly/python-scrapfly) · [Live tests](https://github.com/scrapfly/scrapfly-scrapers/blob/ci-status/status/linkedin-scraper.md)

## Choose a function

With Python 3.12 or later, run `python preview.py` to list the inputs without an API key. See [linkedin.py](linkedin.py) for types and default values.

| Function | Required inputs | Optional inputs |
|---|---|---|
| `scrape_articles` | `urls` | None |
| `scrape_company` | `urls` | None |
| `scrape_job_search` | `keyword`, `location` | `max_pages` |
| `scrape_jobs` | `urls` | None |
| `scrape_profile` | `urls` | None |

## Run a request

Install [Poetry](https://python-poetry.org/) and set `SCRAPFLY_KEY` in your shell using your [dashboard key](https://scrapfly.io/dashboard). Replace the uppercase values with your own inputs. The last argument is a JSON object.

```sh
poetry install --no-root
poetry run python run.py scrape_job_search '{"keyword": "KEYWORD", "location": "LOCATION", "max_pages": 1}'
```

The command prints JSON to standard output. Add `> result.json` to save it. A single call can fetch multiple pages and use [API credits](https://scrapfly.io/pricing). Only request data you have permission to access.

If the command reports a missing argument, check the required inputs above. To test the launcher without sending requests, run `python -m unittest -v test_preview`.

## Extracted fields

Each JSON Schema lists common fields. A page may omit some of them.

### `scrape_job_search`

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "title": {"type": "string"},
      "company": {"type": "string"},
      "address": {"type": "string"},
      "timeAdded": {"type": ["string", "null"]},
      "jobUrl": {"type": "string"},
      "companyUrl": {"type": "string"}
    }
  }
}
```

<details>
<summary><code>scrape_articles</code> · headline, url, publisher, name</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "headline": {"type": "string"},
      "url": {"type": "string"},
      "publisher": {"type": ["string", "null"]},
      "name": {"type": ["string", "null"]},
      "commentCount": {"type": ["integer", "null"]},
      "interactionStatistic": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {
            "interactionType": {"type": "string"},
            "userInteractionCount": {"type": "integer"}
          }
        }
      },
      "datePublished": {"type": "string"},
      "mainEntityOfPage": {"type": "string"},
      "isAccessibleForFree": {"type": "boolean"},
      "image": {
        "type": "object",
        "properties": {"url": {"type": "string"}}
      },
      "author": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "url": {"type": "string"},
          "image": {"type": "string"}
        }
      },
      "articleBody": {"type": "string"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_company</code> · overview</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "overview": {
        "type": "object",
        "properties": {
          "name": {"type": "string"},
          "url": {"type": "string"},
          "description": {"type": "string"},
          "numberOfEmployees": {"type": "integer"},
          "Industry": {"type": "string"},
          "Headquarters": {"type": "string"},
          "Founded": {"type": "string"},
          "Specialties": {"type": "string"}
        }
      }
    }
  }
}
```

</details>

<details>
<summary><code>scrape_jobs</code> · datePosted, employmentType, industry, title</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "datePosted": {"type": "string"},
      "employmentType": {"type": "string"},
      "industry": {"type": "string"},
      "title": {"type": "string"},
      "validThrough": {"type": "string"}
    }
  }
}
```

</details>

<details>
<summary><code>scrape_profile</code> · profile, posts</summary>

```json
{
  "type": "array",
  "items": {
    "type": "object",
    "properties": {
      "profile": {
        "type": "object",
        "properties": {
          "address": {
            "type": "object",
            "properties": {
              "addressLocality": {"type": "string"},
              "addressCountry": {"type": "string"}
            }
          }
        }
      },
      "posts": {
        "type": "array",
        "items": {
          "type": "object",
          "properties": {"name": {"type": "string"}, "url": {"type": "string"}}
        }
      }
    }
  }
}
```

</details>

## Source

The scraper lives in [the Python collection](https://github.com/scrapfly/scrapfly-scrapers/tree/main/linkedin-scraper). This repository adds a single-function launcher and offline tests. [UPSTREAM](UPSTREAM) records the source revision.

[Report a parser issue](https://github.com/scrapfly/scrapfly-scrapers/issues/new) · [License](LICENSE)
