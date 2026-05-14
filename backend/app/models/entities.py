from datetime import datetime

from sqlalchemy import Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    full_name = Column(String(255), nullable=False)
    role = Column(String(32), default="analyst", nullable=False)
    hashed_password = Column(String(255), nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    datasets = relationship("Dataset", back_populates="uploaded_by")


class Dataset(Base):
    __tablename__ = "datasets"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255), nullable=False)
    original_rows = Column(Integer, default=0, nullable=False)
    cleaned_rows = Column(Integer, default=0, nullable=False)
    duplicates_removed = Column(Integer, default=0, nullable=False)
    nulls_filled = Column(Integer, default=0, nullable=False)
    anomalies_detected = Column(Integer, default=0, nullable=False)
    uploaded_by_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    uploaded_by = relationship("User", back_populates="datasets")
    records = relationship("SalesRecord", back_populates="dataset", cascade="all, delete-orphan")


class SalesRecord(Base):
    __tablename__ = "sales_records"

    id = Column(Integer, primary_key=True, index=True)
    dataset_id = Column(Integer, ForeignKey("datasets.id"), index=True, nullable=False)
    order_id = Column(String(80), index=True, nullable=False)
    order_date = Column(Date, index=True, nullable=False)
    customer_id = Column(String(80), index=True, nullable=False)
    customer_name = Column(String(255), nullable=False)
    segment = Column(String(120), default="Unknown", nullable=False)
    region = Column(String(120), index=True, nullable=False)
    country = Column(String(120), default="Unknown", nullable=False)
    product_id = Column(String(80), index=True, nullable=False)
    product_name = Column(String(255), nullable=False)
    category = Column(String(120), index=True, nullable=False)
    quantity = Column(Integer, default=0, nullable=False)
    unit_price = Column(Float, default=0, nullable=False)
    discount = Column(Float, default=0, nullable=False)
    revenue = Column(Float, default=0, nullable=False)
    cost = Column(Float, default=0, nullable=False)
    profit = Column(Float, default=0, nullable=False)
    is_anomaly = Column(Boolean, default=False, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    dataset = relationship("Dataset", back_populates="records")

