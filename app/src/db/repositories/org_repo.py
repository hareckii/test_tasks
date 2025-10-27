from sqlalchemy import and_, func, or_, select
from sqlalchemy.orm import joinedload

from src.db.models.activity import Activity
from src.db.models.building import Building
from src.db.models.organization import Organization
from src.db.repositories.repo import Repository


class OrganizationRepository(Repository):
    async def get_organizations_by_building(self, building_id: int):
        """Список всех организаций в конкретном здании"""
        result = await self.session.execute(
            select(Organization)
            .where(Organization.building_id == building_id)
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
            ),
        )
        return result.scalars().all()

    async def get_organizations_by_activity(self, activity_id: int):
        """Список всех организаций по виду деятельности (включая дочерние)"""
        # Получаем все дочерние активности (до 3 уровня)
        activities_query = select(Activity.id).where(
            or_(
                Activity.id == activity_id,
                Activity.parent_id == activity_id,
                Activity.parent_id.in_(
                    select(Activity.id).where(
                        Activity.parent_id == activity_id,
                    ),
                ),
            ),
        )
        activities_result = await self.session.execute(activities_query)
        activity_ids = [row[0] for row in activities_result]

        result = await self.session.execute(
            select(Organization)
            .join(Organization.activities)
            .where(Activity.id.in_(activity_ids))
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            )
            .distinct(),
        )
        return result.scalars().all()

    async def get_organizations_in_radius(
        self,
        lat: float,
        lon: float,
        radius_km: float,
    ):
        """Список организаций в заданном радиусе (в км)"""
        # Приблизительный расчет расстояния using Haversine formula
        distance_formula = 6371 * func.acos(
            func.cos(func.radians(lat))
            * func.cos(func.radians(Building.latitude))
            * func.cos(func.radians(Building.longitude) - func.radians(lon))
            + func.sin(func.radians(lat))
            * func.sin(func.radians(Building.latitude)),
        )

        result = await self.session.execute(
            select(Organization)
            .join(Organization.building)
            .where(distance_formula <= radius_km)
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            ),
        )
        return result.scalars().all()

    async def get_organizations_in_rectangle(
        self,
        lat_min: float,
        lat_max: float,
        lon_min: float,
        lon_max: float,
    ):
        """Список организаций в прямоугольной области по координатам"""
        result = await self.session.execute(
            select(Organization)
            .join(Organization.building)
            .where(
                and_(
                    Building.latitude.between(lat_min, lat_max),
                    Building.longitude.between(lon_min, lon_max),
                ),
            )
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            ),
        )
        return result.scalars().all()

    async def get_organization_by_id(self, organization_id: int):
        """Полная информация об организации по ID"""
        result = await self.session.execute(
            select(Organization)
            .where(Organization.id == organization_id)
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            ),
        )
        return result.scalar_one_or_none()

    async def search_organizations_by_activity_tree(self, activity_name: str):
        """Поиск организаций по дереву видов деятельности"""
        # Находим корневую активность
        root_activity_result = await self.session.execute(
            select(Activity.id).where(Activity.name == activity_name),
        )
        root_activity = root_activity_result.scalar_one_or_none()

        if not root_activity:
            return []

        # Получаем все дочерние активности (до 3 уровня)
        activities_query = select(Activity.id).where(
            or_(
                Activity.id == root_activity,
                Activity.parent_id == root_activity,
                Activity.parent_id.in_(
                    select(Activity.id).where(
                        Activity.parent_id == root_activity,
                    ),
                ),
            ),
        )
        activities_result = await self.session.execute(self, activities_query)
        activity_ids = [row[0] for row in activities_result]

        result = await self.session.execute(
            select(Organization)
            .join(Organization.activities)
            .where(Activity.id.in_(activity_ids))
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            )
            .distinct(),
        )
        return result.scalars().all()

    async def search_organizations_by_name(self, name: str):
        """Поиск организаций по названию"""
        result = await self.session.execute(
            select(Organization)
            .where(Organization.name.ilike(f"%{name}%"))
            .options(
                joinedload(Organization.activities),
                joinedload(Organization.phones),
                joinedload(Organization.building).joinedload(
                    Building.address,
                ),
            ),
        )
        return result.scalars().all()
