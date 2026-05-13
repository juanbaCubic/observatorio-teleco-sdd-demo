from __future__ import annotations

from dataclasses import dataclass
import re
import unicodedata


NO_DISPONIBLE = "No disponible"


@dataclass
class SalaryResult:
    eur_year: int | str
    origen: str


def parse_salary(raw: str) -> SalaryResult:
    origen = "" if raw is None else str(raw)
    text = origen.strip()

    if _is_not_available(text):
        return SalaryResult(eur_year=NO_DISPONIBLE, origen=origen)

    annual_range = _parse_range(text)
    if annual_range is not None:
        low, high = annual_range
        return SalaryResult(eur_year=round((low + high) / 2), origen=origen)

    k_value = _parse_k_value(text)
    if k_value is not None:
        return SalaryResult(eur_year=k_value, origen=origen)

    direct_value = _parse_first_number(text)
    if direct_value is None:
        return SalaryResult(eur_year=NO_DISPONIBLE, origen=origen)

    if _is_monthly(text):
        return SalaryResult(eur_year=direct_value * 12, origen=origen)

    return SalaryResult(eur_year=direct_value, origen=origen)


def _is_not_available(text: str) -> bool:
    normalized = _normalize_text(text)
    return normalized in {"", "no disponible", "segun valia"}


def _parse_range(text: str) -> tuple[int, int] | None:
    normalized = text.replace("–", "-").replace("—", "-")
    match = re.search(r"(\d[\d.,]*)\s*-\s*(\d[\d.,]*)", normalized)
    if not match:
        return None

    low = _parse_number(match.group(1))
    high = _parse_number(match.group(2))
    if low is None or high is None:
        return None

    return low, high


def _parse_k_value(text: str) -> int | None:
    match = re.search(r"\b(\d+(?:[.,]\d+)?)\s*k\b", text.lower())
    if not match:
        return None

    value = match.group(1).replace(",", ".")
    return round(float(value) * 1000)


def _parse_first_number(text: str) -> int | None:
    match = re.search(r"\d[\d.,]*", text)
    if not match:
        return None

    return _parse_number(match.group(0))


def _parse_number(value: str) -> int | None:
    cleaned = value.strip().replace(".", "").replace(",", ".")
    try:
        return round(float(cleaned))
    except ValueError:
        return None


def _is_monthly(text: str) -> bool:
    return "mes" in _normalize_text(text)


def _normalize_text(text: str) -> str:
    decomposed = unicodedata.normalize("NFKD", text.strip().lower())
    without_accents = "".join(char for char in decomposed if not unicodedata.combining(char))
    return " ".join(without_accents.split())
