from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from pers_org.shared.model import persoon_organisatie
from pers_org.shared.model import Base
from pers_org.shared.model import SystemFieldsMixin


class Organisatie(SystemFieldsMixin, Base):
    __tablename__ = "organisatie"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    naam: Mapped[str] = mapped_column(String, nullable=False)

    personen: Mapped[list["Persoon"]] = relationship(  # noqa: F821
        "Persoon",
        secondary=persoon_organisatie,
        back_populates="organisaties",
        lazy="selectin",
    )
