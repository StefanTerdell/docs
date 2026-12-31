#!/usr/bin/env python
"""Generate or update documentation files from upstream data sources."""

import json
import os
import sys

import click
import requests

# ---------------------------------------------------------------------------
# Module-level dispatch table: maps file paths to handler
# functions.  Each handler receives the file path and is responsible for
# deciding whether it owns that file.
# ---------------------------------------------------------------------------
handlers: dict[str, callable] = {}


def register_handler(path_pattern: str):
    """Decorator: register a handler for files matching *path_pattern*."""

    def wrapper(fn):
        handlers[path_pattern] = fn
        return fn

    return wrapper


# ---------------------------------------------------------------------------
# llms.json handler
# ---------------------------------------------------------------------------

def api_base_url() -> str:
    """Return the base URL for the Cleura AI inference API."""
    return os.environ.get(
        "OPENAI_API_BASE_URL",
        "https://inference.cleura.cloud/v1",
    )


def api_key() -> str:
    """Return the API key from the environment."""
    return os.environ.get("OPENAI_API_KEY", "")


def fetch_models(base_url: str, key: str) -> list[dict]:
    """Fetch the list of available models from the API.

    Uses the OpenAI-compatible ``GET /v1/models`` endpoint.
    """
    url = f"{base_url}/models"
    headers = {"Authorization": f"Bearer {key}"}

    click.echo(f"Fetching models from {url} …")
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    data = response.json()
    models = data.get("data", [])
    click.echo(f"Received {len(models)} model(s).")
    return models


def model_entry(model: dict) -> dict:
    """Return the model card fields that the documentation shows."""
    card = model.get("cleura") or model.get("cleura_model_card") or {}

    missing = [f for f in ("author", "summary") if not card.get(f)]
    if missing:
        raise click.ClickException(
            f"model card of {model['id']} lacks: {', '.join(missing)}"
        )

    fields = ("author", "author_link", "summary")
    return {"name": model["id"]} | {f: card[f] for f in fields if card.get(f)}


@register_handler("data/llms.json")
def handle_llms(path: str, excluded: tuple[str, ...]) -> None:
    """Handle ``data/llms.json``."""
    if not path.endswith("data/llms.json"):
        return

    key = api_key()
    if not key:
        click.echo("Error: OPENAI_API_KEY is not set.", err=True)
        sys.exit(1)

    base_url = api_base_url()
    models = fetch_models(base_url, key)
    # A shutdown_date marks a deprecated model.
    models = [
        m for m in models
        if m["id"] not in excluded and not m.get("shutdown_date")
    ]
    if not models:
        raise click.ClickException("no models left to list")

    # Sort alphabetically by model ID so the file is reproducible.
    models = sorted(models, key=lambda m: m["id"])
    entries = [model_entry(m) for m in models]

    with open(path, "w", encoding="utf-8") as f:
        json.dump({"llms": entries}, f, ensure_ascii=False, indent=2)
        f.write("\n")

    click.echo(f"Updated {path} with {len(entries)} model(s).")


# ---------------------------------------------------------------------------
# CLI entry-point
# ---------------------------------------------------------------------------

# Collect every path that handlers mention in their docstrings
# (which are formatted as ``path/to/file``).
HANDLER_PATHS: list[str] = []
for fn in handlers.values():
    if fn.__doc__:
        for part in fn.__doc__.split():
            if part.startswith("``") and part.endswith("``"):
                HANDLER_PATHS.append(part.strip("`"))
            elif part.startswith("``") and part.endswith("``."):
                HANDLER_PATHS.append(part.rstrip(".").strip("`"))


class _HelpCommand(click.Command):
    """Command that appends a paths listing to the help text."""

    def get_help(self, ctx: click.Context) -> str:
        text = super().get_help(ctx)
        if HANDLER_PATHS:
            text += "\n\nSupported paths:"
            for p in HANDLER_PATHS:
                text += f"\n  {p}"
        return text


@click.command(cls=_HelpCommand)
@click.argument("path", type=click.Path(exists=True))
@click.option(
    "--exclude",
    "excluded",
    multiple=True,
    help="Do not list the model with this name (repeatable).",
)
def main(path: str, excluded: tuple[str, ...]) -> None:
    """Generate or update documentation files from upstream data sources.

    Models that the API returns with a shutdown_date are not listed.
    """

    for suffix, handler in handlers.items():
        handler(path, excluded)


if __name__ == "__main__":
    main()
