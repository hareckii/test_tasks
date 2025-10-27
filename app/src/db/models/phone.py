from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from src.db.config import Base


class Phone(Base):
    __tablename__ = "phones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    country_code = Column(String(5), nullable=False)
    provider_code = Column(String(5), nullable=False)
    phone_number = Column(String(20), nullable=False)
    organization_id = Column(
        Integer, ForeignKey("organizations.id"), nullable=False,
    )

    # Связь с организацией (многие-к-одному)
    organization = relationship("Organization", back_populates="phones")

    @property
    def number(self):
        parts = [
            self.country_code,
            self.provider_code,
            self.phone_number,
            ]
        return " ".join(parts)

    def __repr__(self):
        return f"<Phone({self.phone_number})>"
