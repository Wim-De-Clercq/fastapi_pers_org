from pers_org.exceptions import BusinessRuleViolation
from pers_org.organisatie.model import Organisatie

_MAX_NAAM_LENGTH = 100


def naam_niet_leeg(organisatie: Organisatie) -> None:
    if not organisatie.naam or not organisatie.naam.strip():
        raise BusinessRuleViolation(field="naam", message="Naam mag niet leeg zijn")


def naam_max_lengte(organisatie: Organisatie) -> None:
    if len(organisatie.naam) > _MAX_NAAM_LENGTH:
        raise BusinessRuleViolation(
            field="naam",
            message=f"Naam mag maximaal {_MAX_NAAM_LENGTH} tekens bevatten",
        )


def naam_begint_met_hoofdletter(organisatie: Organisatie) -> None:
    if not organisatie.naam[0].isupper():
        raise BusinessRuleViolation(
            field="naam",
            message="Naam van een organisatie moet beginnen met een hoofdletter",
        )


def check(organisatie: Organisatie) -> None:
    naam_niet_leeg(organisatie)
    naam_max_lengte(organisatie)
    naam_begint_met_hoofdletter(organisatie)
