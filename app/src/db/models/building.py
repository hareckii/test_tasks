from sqlalchemy import Column, Float, ForeignKey, Integer
from sqlalchemy.orm import relationship

from src.db.config import Base


class Building(Base):
    __tablename__ = "buildings"

    id = Column(Integer, primary_key=True, autoincrement=True)
    address_id = Column(
        Integer, ForeignKey("addresses.id"), nullable=False, unique=True,
    )
    latitude = Column(Float, nullable=False)  # Широта
    longitude = Column(Float, nullable=False)  # Долгота

    # Связь с адресом (один-к-одному)
    address = relationship("Address", back_populates="building_rel")

    # Связь с организациями (одно здание - много организаций)
    organizations = relationship("Organization", back_populates="building")

    def __repr__(self):
        return f"<Building({self.address.get_full_address()})>"
