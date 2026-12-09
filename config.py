from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()


def _require(key: str) -> str:
    value = os.getenv(key)
    if value is None or not value.strip():
        raise RuntimeError(f"Missing required environment variable: {key}")
    return value.strip()


def _optional(key: str) -> str | None:
    value = os.getenv(key)
    return value.strip() if value and value.strip() else None


def _require_int(key: str, default: int | None = None) -> int:
    raw = os.getenv(key)
    if raw is None or not raw.strip():
        if default is not None:
            return default
        raise RuntimeError(f"Missing required integer environment variable: {key}")
    try:
        return int(raw.strip())
    except ValueError as exc:
        raise RuntimeError(f"{key} must be an integer, got {raw!r}") from exc


def _parse_hex_colour(key: str, default: str = "5865F2") -> int:
    raw = os.getenv(key, default).strip().lower().removeprefix("#").removeprefix("0x")
    try:
        return int(raw, 16)
    except ValueError as exc:
        raise RuntimeError(f"{key} must be a valid hex colour, got {raw!r}") from exc


@dataclass(frozen=True, slots=True)
class LavalinkConfig:
    host: str
    port: int
    password: str

@dataclass(frozen=True, slots=True)
class MySQLConfig:
    host: str
    port: int
    user: str
    password: str
    database: str
    table: str


@dataclass(frozen=True, slots=True)
class Settings:
    discord_token: str
    embed_colour: int
    default_banner_url: str
    lavalink: LavalinkConfig
    mysql: MySQLConfig
    spotify_client_id: str | None = None
    spotify_client_secret: str | None = None


def load_settings() -> Settings:
    return Settings(
        discord_token=_require("TOKEN"),  # Match whatever token key main.py uses
        embed_colour=_parse_hex_colour("COLOUR"),
        default_banner_url=_require("DEF_BAN"),
        spotify_client_id=_optional("SPOT_CLI"),
        spotify_client_secret=_optional("SPOT_SEC"),
        lavalink=LavalinkConfig(
            host=_require("LLIP"),
            port=_require_int("LLPORT", default=2333),
            password=_require("LLPASS")
        ),
        mysql=MySQLConfig(
            host=_require("MYSQLIP"),
            port=_require_int("MYSQLPORT", default=3306),
            user=_require("MYSQLUSER"),
            password=_require("MYSQLPASS"),
            database=_require("MYSQLDB"),
            table=_require("MYSQLTB"),
        ),
    )


settings = load_settings()