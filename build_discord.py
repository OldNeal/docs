"""Include Discord in the Telegram build and local MkDocs preview."""

from pathlib import Path
from urllib.parse import urljoin

from mkdocs.commands.build import build
from mkdocs.config import load_config


def on_post_build(config):
    discord_config = load_config(
        config_file=str(Path(__file__).with_name("mkdocs.discord.yml")),
        site_dir=str(Path(config.site_dir) / "discord"),
        site_url=urljoin(config.site_url, "discord/"),
        strict=config.strict,
    )
    build(discord_config)
