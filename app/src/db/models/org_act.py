from sqlalchemy import Column, ForeignKey, Integer, Table

from src.db.config import Base

organization_activity = Table(
    "organization_activity",
    Base.metadata,
    Column("organization_id", Integer, ForeignKey("organizations.id")),
    Column("activity_id", Integer, ForeignKey("activities.id")),
)
