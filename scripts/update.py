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

def admin_base_url() -> str:
    """Return the base URL of the Cleura AI Inference Service."""
    return os.environ.get(
        "CLEURA_AI_BASE_URL",
        "https://ai.cleura.cloud",
    ).rstrip("/")


def api_key() -> str:
    """Return the API key from the environment."""
    return os.environ.get("CLEURA_AI_API_KEY", "")


def fetch_models(base_url: str, key: str) -> list[dict]:
    """Fetch the list of models from the admin API.

    Uses ``GET /admin/v1/models``, which includes the model card fields.
    """
    url = f"{base_url}/admin/v1/models"
    headers = {"Authorization": f"Bearer {key}"}

    click.echo(f"Fetching models from {url} …")
    response = requests.get(url, headers=headers, timeout=30)
    response.raise_for_status()

    models = response.json()
    click.echo(f"Received {len(models)} model(s).")
    return models


def select_models(
    models: list[dict],
    server_ids: tuple[str, ...],
    excluded: tuple[str, ...],
) -> list[dict]:
    """Return the models to list in the documentation.

    Keeps the models that run on one of the *server_ids* (all models, if
    there are none), except the ones named in *excluded*.
    """
    return [
        m for m in models
        if (not server_ids or m.get("server_id") in server_ids)
        and m["name"] not in excluded
    ]


def model_entry(model: dict) -> dict:
    """Return the model card fields that the documentation shows."""
    missing = [f for f in ("author", "summary") if not model.get(f)]
    if missing:
        raise click.ClickException(
            f"model card of {model['name']} lacks: {', '.join(missing)}"
        )

    fields = ("name", "author", "author_link", "summary")
    return {f: model[f] for f in fields if model.get(f)}


@register_handler("data/llms.json")
def handle_llms(
    path: str,
    server_ids: tuple[str, ...],
    excluded: tuple[str, ...],
) -> None:
    """Handle ``data/llms.json``."""
    if not path.endswith("data/llms.json"):
        return

    key = api_key()
    if not key:
        click.echo("Error: CLEURA_AI_API_KEY is not set.", err=True)
        sys.exit(1)

    models = fetch_models(admin_base_url(), key)
    models = select_models(models, server_ids, excluded)
    if not models:
        raise click.ClickException("no models left to list")

    # Sort alphabetically by model name so the file is reproducible.
    entries = sorted(map(model_entry, models), key=lambda e: e["name"])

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
    "--server-id",
    "server_ids",
    multiple=True,
    help="List only models that run on this server (repeatable).",
)
@click.option(
    "--exclude",
    "excluded",
    multiple=True,
    help="Do not list the model with this name (repeatable).",
)
def main(
    path: str,
    server_ids: tuple[str, ...],
    excluded: tuple[str, ...],
) -> None:
    """Generate or update documentation files from upstream data sources."""

    for suffix, handler in handlers.items():
        handler(path, server_ids, excluded)


if __name__ == "__main__":
    main()
