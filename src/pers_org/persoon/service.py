from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from pers_org.database import get_db
from pers_org.persoon import mapper
from pers_org.persoon import rules
from pers_org.persoon.model import Persoon
from pers_org.persoon.schema import PersoonCreate
from pers_org.persoon.schema import PersoonUpdate


class PersoonService:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def get_personen(self) -> list[Persoon]:
        result = await self.db.execute(select(Persoon))
        return list(result.scalars().all())

    async def get_persoon(self, persoon_id: int) -> Persoon | None:
        result = await self.db.execute(select(Persoon).where(Persoon.id == persoon_id))
        return result.scalar_one_or_none()

    async def create_persoon(self, data: PersoonCreate) -> Persoon:
        persoon = mapper.build_persoon(data)
        self.db.add(persoon)
        await self.db.flush()
        await self.db.refresh(persoon)
        rules.check(persoon)
        return persoon

    async def update_persoon(self, persoon: Persoon, data: PersoonUpdate) -> Persoon:
        mapper.apply_update(persoon, data)
        await self.db.flush()
        await self.db.refresh(persoon)
        rules.check(persoon)
        return persoon

    async def delete_persoon(self, persoon: Persoon) -> None:
        await self.db.delete(persoon)

    async def add_organisatie(
        self, persoon: Persoon, organisatie_id: int
    ) -> Persoon | None:
        from pers_org.organisatie.model import Organisatie

        result = await self.db.execute(
            select(Organisatie).where(Organisatie.id == organisatie_id)
        )
        organisatie = result.scalar_one_or_none()
        if organisatie is None:
            return None
        if organisatie not in persoon.organisaties:
            persoon.organisaties.append(organisatie)
            await self.db.flush()
            await self.db.refresh(persoon)
        return persoon

    async def remove_organisatie(
        self, persoon: Persoon, organisatie_id: int
    ) -> Persoon | None:
        from pers_org.organisatie.model import Organisatie

        result = await self.db.execute(
            select(Organisatie).where(Organisatie.id == organisatie_id)
        )
        organisatie = result.scalar_one_or_none()
        if organisatie is None:
            return None
        if organisatie in persoon.organisaties:
            persoon.organisaties.remove(organisatie)
            await self.db.flush()
            await self.db.refresh(persoon)
        return persoon
