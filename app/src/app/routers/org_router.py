from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from src.db import *  # noqa: F403
from src.db.config import database
from src.db.repositories.org_repo import OrganizationRepository

router = APIRouter(
    prefix="/organizations",
)

@router.get("/buildings/{building_id}")
async def get_org_by_building_id(
    building_id: int,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.get_organizations_by_building(building_id)
    if not res:
        raise HTTPException(
            status_code=404,
            detail=f"Do not find any organizations by {building_id=}",
        )
    return res


@router.get("/activities/tree")
async def get_orgs_by_activity_tree(
    activity_name: str,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.search_organizations_by_activity_tree(activity_name)
    if not res:
        raise HTTPException(
            status_code=404,
            detail="Do not find organizations by activity tree with "
            f"{activity_name=}",
        )
    return res


@router.get("/activities/{activity_id}")
async def get_orgs_by_activity(
    activity_id: int,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.get_organizations_by_activity(activity_id)
    if not res:
        raise HTTPException(
            status_code=404,
            detail=f"Do not find any organizations by {activity_id=}",
        )
    return res


@router.get("/in_radius/{radius}")
async def get_orgs_in_radius(
    longitude: float,
    latitude: float,
    radius: float,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.get_organizations_in_radius(
        lon=longitude,
        lat=latitude,
        radius_km=radius,
    )
    if not res:
        raise HTTPException(
            status_code=404,
            detail=f"Do not find any organizations in {radius=}. "
            f"Search from point: {latitude=}, {longitude=}",
        )
    return res


@router.get("/in_rectangle")
async def get_orgs_in_rectangle(
    long_min: float,
    long_max: float,
    lat_min: float,
    lat_max: float,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.get_organizations_in_rectangle(
        lat_min,
        lat_max,
        long_min,
        long_max,
    )
    if not res:
        raise HTTPException(
            status_code=404,
            detail="Do not find any organizations in rectangle: "
            f"({lat_min}, {long_min}), ({lat_max}, {long_max})",
        )
    return res


@router.get("/")
async def get_org_by_name(
    org_name: str,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.search_organizations_by_name(org_name)
    if not res:
        raise HTTPException(
            status_code=404,
            detail=f"Do not find organization with {org_name=}",
        )
    return res


@router.get("/{org_id}")
async def get_org_by_id(
    org_id: int,
    session: Annotated[AsyncSession, Depends(database.get_session)],
):
    repository = OrganizationRepository(session)
    res = await repository.get_organization_by_id(org_id)
    if not res:
        raise HTTPException(
            status_code=404,
            detail=f"Do not find organization with {org_id=}",
        )
    return res
