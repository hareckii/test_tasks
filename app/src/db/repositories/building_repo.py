from sqlalchemy import select
from sqlalchemy.orm import joinedload

from src.db.models.building import Building
from src.db.models.organization import Organization
from src.db.repositories.repo import Repository


class BuildingRepository(Repository):
    async def get_all_buildings(self):
        """Список всех зданий"""
        result = await self.session.execute(
            select(Building).options(
                joinedload(Building.address),
                joinedload(Building.organizations).joinedload(
                    Organization.activities,
                ),
            ),
        )
        return result.scalars().all()
