"""
Business rules for Persoon.

De meest basic data validatie gebeurt door pydantic schemas.
Een int moet een int zijn, enz.
De data moet passen in de database.

Maar of de data effectief ook correct is, zit hier.
Deze rules werken met DB modellen, niet met pydantic schemas.

(De validatie die hier staat is iets te basic, en zou voor een stuk in
 pydantic kunnen zitten (niet leeg, max length etc).
 De geschreven 'rules' zijn slechts ter illustratie om iets te hebben.
"""

from pers_org.exceptions import BusinessRuleViolation
from pers_org.persoon.model import Persoon

_RESERVED_NAAM = "Anoniem"
_MAX_NAAM_LENGTH = 100


def naam_niet_leeg(persoon: Persoon) -> None:
    if not persoon.naam or not persoon.naam.strip():
        raise BusinessRuleViolation(field="naam", message="Naam mag niet leeg zijn")


def naam_max_lengte(persoon: Persoon) -> None:
    if len(persoon.naam) > _MAX_NAAM_LENGTH:
        raise BusinessRuleViolation(
            field="naam",
            message=f"Naam mag maximaal {_MAX_NAAM_LENGTH} tekens bevatten",
        )


def anoniem_alleen_voor_niet_zichtbaar(persoon: Persoon) -> None:
    if persoon.naam == _RESERVED_NAAM and persoon.zichtbaarheid:
        raise BusinessRuleViolation(
            field="naam",
            message=(
                f'"{_RESERVED_NAAM}" is een gereserveerde naam en mag alleen'
                " worden gebruikt voor niet-zichtbare personen"
            ),
        )


def check(persoon: Persoon) -> None:
    naam_niet_leeg(persoon)
    naam_max_lengte(persoon)
    anoniem_alleen_voor_niet_zichtbaar(persoon)
