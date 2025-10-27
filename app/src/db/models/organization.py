from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from src.db.config import Base
from src.db.models.org_act import organization_activity


class Organization(Base):
    __tablename__ = "organizations"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(255), nullable=False)
    building_id = Column(Integer, ForeignKey("buildings.id"), nullable=False)

    # Связь с зданием (многие-к-одному)
    building = relationship("Building", back_populates="organizations")

    # Связь с видами деятельности (многие-ко-многим)
    activities = relationship(
        "Activity",
        secondary=organization_activity,
        back_populates="organizations",
    )

    # Связь с телефонами (один-ко-многим)
    phones = relationship("Phone", back_populates="organization")

    def __repr__(self):
        return f"<Organization({self.name})>"
