"""Run one scraper function with named arguments supplied as JSON."""

import argparse
import asyncio
import json
import os
import sys
from contextlib import redirect_stdout
from datetime import date
from decimal import Decimal
from uuid import uuid4

from preview import Example


class Scraper:
    @staticmethod
    def encode(value):
        if isinstance(value, date):
            return value.isoformat()
        if isinstance(value, Decimal):
            return str(value)
        raise TypeError(f"Unsupported output type: {type(value).__name__}")

    @staticmethod
    async def run(name: str, inputs: dict):
        import linkedin as scraper

        scraper.BASE_CONFIG.update(tags=["linkedin-scraper"], correlation_id=f"example-{uuid4().hex}")
        if name == "scrape_articles":
            return await scraper.scrape_articles(**inputs)
        if name == "scrape_company":
            return await scraper.scrape_company(**inputs)
        if name == "scrape_job_search":
            return await scraper.scrape_job_search(**inputs)
        if name == "scrape_jobs":
            return await scraper.scrape_jobs(**inputs)
        if name == "scrape_profile":
            return await scraper.scrape_profile(**inputs)
        raise ValueError(f"Unknown function: {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("function", choices=Example.describe())
    parser.add_argument("inputs", help="JSON object with the function's named arguments")
    args = parser.parse_args()
    try:
        values = json.loads(args.inputs)
        Example.validate(args.function, values)
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    if not os.getenv("SCRAPFLY_KEY"):
        parser.error("Set SCRAPFLY_KEY in your environment")
    with redirect_stdout(sys.stderr):
        result = asyncio.run(Scraper.run(args.function, values))
    print(json.dumps(result, default=Scraper.encode, indent=2, ensure_ascii=False))
