from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from src.db.config import Base
from src.db.models.org_act import organization_activity


class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    parent_id = Column(Integer, ForeignKey("activities.id"), nullable=True)

    # Древовидная структура (самореференциальная связь)
    parent = relationship(
        "Activity", remote_side=[id], back_populates="children",
    )
    children = relationship("Activity", back_populates="parent")

    # Связь с организациями (многие-ко-многим)
    organizations = relationship(
        "Organization",
        secondary=organization_activity,
        back_populates="activities",
    )

    def __repr__(self):
        return f"<Activity({self.name})>"
