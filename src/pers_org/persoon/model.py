from sqlalchemy import Boolean
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import Mapped
from sqlalchemy.orm import mapped_column
from sqlalchemy.orm import relationship

from pers_org.shared.model import persoon_organisatie
from pers_org.shared.model import Base
from pers_org.shared.model import SystemFieldsMixin


class Persoon(SystemFieldsMixin, Base):
    __tablename__ = "persoon"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    naam: Mapped[str] = mapped_column(String, nullable=False)
    zichtbaarheid: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    organisaties: Mapped[list["Organisatie"]] = relationship(  # noqa: F821
        "Organisatie",
        secondary=persoon_organisatie,
        back_populates="personen",
        lazy="selectin",
    )
