from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

from src.db.config import Base


class Address(Base):
    __tablename__ = "addresses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    country = Column(String(100), nullable=False, default="Россия")
    city = Column(String(100), nullable=False)
    street = Column(String(100), nullable=False)
    house = Column(String(20), nullable=False)

    # Связь с зданиями (один адрес - одно здание)
    building_rel = relationship(
        "Building", back_populates="address", uselist=False,
    )

    @property
    def full_address(self):
        """Возвращает полный адрес в виде строки"""
        address_parts = [
            f"г. {self.city}",
            f"ул. {self.street}",
            f"д. {self.house}",
        ]

        return ", ".join(address_parts)

    def __repr__(self):
        return f"<Address({self.get_full_address()})>"
