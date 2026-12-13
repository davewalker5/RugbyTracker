from __future__ import annotations

import sqlite3
import tomllib
from pathlib import Path

import pytest

from rugby_tracker.database import apply_migrations, connect
from rugby_tracker.services import RugbyService
from rugby_tracker.standings import reload_rulesets


@pytest.fixture(scope="session")
def project_version() -> str:
    """Read the declared version from the repository's package metadata.

    :return: Version declared in pyproject.toml.
    """
    project_file = Path(__file__).resolve().parents[1] / "pyproject.toml"
    with project_file.open("rb") as metadata:
        return tomllib.load(metadata)["project"]["version"]


@pytest.fixture
def database(tmp_path):
    path = tmp_path / "rugby.db"
    apply_migrations(path)
    return path


@pytest.fixture(autouse=True)
def ruleset_registry(database):
    """Populate the compatibility registry from each test database."""
    connection = connect(database)
    reload_rulesets(connection)
    connection.close()


@pytest.fixture
def connection(database):
    connection = connect(database)
    yield connection
    connection.close()


@pytest.fixture
def service(connection: sqlite3.Connection):
    return RugbyService(connection)


@pytest.fixture
def core_records(service: RugbyService):
    england = service.save_country(name="England")
    bath_country = service.save_country(name="Bath")
    leicester_country = service.save_country(name="Leicester Tigers")
    venue = service.save_venue(name="The Rec", town_city="Bath", country_id=england)
    away_venue = service.save_venue(
        name="Welford Road", town_city="Leicester", country_id=england
    )
    home = service.save_team(
        name="Bath", country_id=bath_country, gender="Men", home_venue_id=venue
    )
    away = service.save_team(
        name="Leicester Tigers",
        country_id=leicester_country,
        gender="Men",
        home_venue_id=away_venue,
    )
    competition = service.save_competition(
        name="Premiership Rugby", season="2025/26", gender="Men"
    )
    referee = service.save_referee(name="Luke Pearce")
    return {
        "venue": venue,
        "away_venue": away_venue,
        "home": home,
        "away": away,
        "competition": competition,
        "referee": referee,
        "england": england,
        "bath_country": bath_country,
        "leicester_country": leicester_country,
    }
