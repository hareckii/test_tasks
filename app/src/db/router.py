
from fastapi import APIRouter

from src.db import *  # noqa: F403
from src.db.config import database

router = APIRouter()


@router.delete("/admin/reboot_db")
async def reboot_db():
    await database.drop_tables()
    await database.create_tables()



