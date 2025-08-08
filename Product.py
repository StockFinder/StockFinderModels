import uuid

from sqlalchemy import JSON, Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from .base import Base


class Product(Base):
    __tablename__ = "products"

    _id = Column(Integer, primary_key=True)

    name        = Column(String,  nullable=False)
    url         = Column(String,  nullable=False)
    price       = Column(Float,   nullable=False, server_default="-1")
    stock       = Column(Boolean, nullable=False, server_default="0")

    short_name  = Column(String,  nullable=True)
    shop_name   = Column(String,  nullable=False)
    shop_id     = Column(Integer, nullable=False)
    part_number = Column(String,  nullable=True)
    image       = Column(String,  nullable=True)
    refurbished = Column(Boolean, nullable=False, server_default="False")
    
    uuid        = Column(UUID(as_uuid=True), default=uuid.uuid4)

    created_at  = Column(DateTime, server_default=func.now())
    updated_at  = Column(DateTime, server_default=func.now(), onupdate=func.now())

    UniqueConstraint(uuid, name="u_uuid")
    UniqueConstraint(shop_name, shop_id, name='shop_name_id')
