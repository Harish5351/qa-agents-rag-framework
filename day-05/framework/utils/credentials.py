"""Builds the username and password that a step describes in words."""

from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

from support.world import World


@dataclass(frozen=True)
class Credentials:
    username: str
    password: str


def unique_username(base: str):
    return f"{base}_{datetime.now():%Y%m%d_%H%M%S}_{uuid4().hex[:6]}"


def build_credentials(world: World, details: str):
    """Turn words from a feature file, such as "a wrong password", into details."""
    context, password = world.scenario_context, world.config.test_password
    if details in ("new details", "only a username", "an unknown username"):
        context.username = unique_username(world.config.test_user)
    match details:
        case "new details" | "the correct details" | "the same details" | "an unknown username":
            return Credentials(context.username, password)
        case "only a username" | "the correct username only":
            return Credentials(context.username, "")
        case "only a password":
            return Credentials("", password)
        case "no details":
            return Credentials("", "")
        case "a wrong password" | "a username that is taken":
            return Credentials(context.username, context.scenario_data.text("password"))
        case "the username in lower case":
            return Credentials(context.username.lower(), password)
        case "the password in lower case":
            return Credentials(context.username, password.lower())
    raise ValueError(f"Unknown details '{details}' in scenario '{context.scenario_name}'.")
