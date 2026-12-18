"""Helpers for identifying PlayStation 1 POPStarter VCD images."""

import os
import re
from pathlib import Path

import requests
import yaml


PS1_GAME_DB_URL = (
    "https://raw.githubusercontent.com/stenzek/duckstation/"
    "master/data/resources/gamedb.yaml"
)
PS1_GAME_DB_CACHE_FILE = "duckstation_gamedb.yaml"
PS1_VCD_HEADER_SIZE = 0x100000  # POPStarter VCDs have a 1 MiB TOC/header.
PS1_VCD_SIGNATURE_OFFSET = 0x400
PS1_VCD_SIGNATURE = b"kHn"
PS1_IMAGE_SCAN_SIZE = 150 * 1024

# The serial is stored in SYSTEM.CNF / the boot executable, commonly as
# SLUS_013.69. Include Japanese and demo prefixes as well.
PS1_SERIAL_PATTERN = re.compile(
    r"\b(S[A-Z]{3})[_\- ](\d{3})\.(\d{2})\b",
    re.IGNORECASE,
)


def extract_ps1_gameid_from_vcd(vcd_path):
    """Read the serial from the raw CD data embedded after the VCD header."""
    path = Path(vcd_path)
    if path.stat().st_size <= PS1_VCD_HEADER_SIZE:
        raise ValueError("File is too small to be a POPStarter VCD.")

    with path.open("rb") as source:
        source.seek(PS1_VCD_SIGNATURE_OFFSET)
        signature = source.read(len(PS1_VCD_SIGNATURE))
        if signature != PS1_VCD_SIGNATURE:
            raise ValueError("Missing POPStarter VCD signature (kHn).")

        source.seek(PS1_VCD_HEADER_SIZE)
        sample = source.read(PS1_IMAGE_SCAN_SIZE)

    text = sample.decode("latin-1", errors="ignore")
    match = PS1_SERIAL_PATTERN.search(text)

    # Some conversion tools include the serial in the output filename. Use it
    # as a fallback for discs whose boot data does not expose a standard ID.
    if not match:
        match = PS1_SERIAL_PATTERN.search(path.stem)

    if not match:
        return None

    prefix, first_digits, last_digits = match.groups()
    return "{}_{}.{}".format(prefix.upper(), first_digits, last_digits)


def normalize_ps1_gameid(gameid):
    """Convert a POPStarter serial such as SCES_014.38 to SCES-01438."""
    match = PS1_SERIAL_PATTERN.search(str(gameid))
    if not match:
        return None
    prefix, first_digits, last_digits = match.groups()
    return "{}-{}{}".format(prefix.upper(), first_digits, last_digits)


def load_ps1_game_database(log=None):
    """Load DuckStation's PS1 serial database, caching it locally."""
    cache_path = Path(PS1_GAME_DB_CACHE_FILE)

    if cache_path.is_file():
        try:
            with cache_path.open("r", encoding="utf-8") as source:
                database = yaml.safe_load(source)
            if isinstance(database, dict):
                if log:
                    log("Loaded cached PlayStation game database.")
                return database
        except (OSError, yaml.YAMLError) as error:
            if log:
                log("[WARN] Cached PlayStation game database is invalid: {}".format(error))

    response = requests.get(PS1_GAME_DB_URL, timeout=60)
    response.raise_for_status()
    database = yaml.safe_load(response.text)
    if not isinstance(database, dict):
        raise ValueError("DuckStation returned an invalid PlayStation game database.")

    temporary_path = cache_path.with_suffix(cache_path.suffix + ".tmp")
    temporary_path.write_text(response.text, encoding="utf-8")
    os.replace(str(temporary_path), str(cache_path))

    if log:
        log("Downloaded and cached PlayStation game database.")
    return database


def lookup_ps1_game_name(gameid, database):
    """Look up a PS1 serial in DuckStation's game database."""
    normalized_id = normalize_ps1_gameid(gameid)
    if not normalized_id or not isinstance(database, dict):
        return None

    entry = database.get(normalized_id)
    if not isinstance(entry, dict):
        return None

    return entry.get("name") or entry.get("localizedName") or entry.get("saveName")
