from sqlalchemy.orm import ( Mapped,
                            mapped_column, 
                            relationship)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import (Column, DateTime, ForeignKey,
                        MetaData, Table, Text, func,
                        CheckConstraint
                        )
from typing import Optional
import uuid
from sqlalchemy.types import Uuid as PG_UUID
# from configs.config import DB_SCHEMA
import datetime
import os


Base = declarative_base()

# class JarvisBase(DeclarativeBase):
#     metadata = MetaData(
#         # schema=DB_SCHEMA or "public",
#         naming_convention={
#             'ix':'ix_%(column_0_label)s',
#             'uq':'uq_%(table_name)s_%(column_0_name)s',
#             'ck':'ck%(table_name)s_`%(constraint_name)s`',
#             'fk':'fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s',
#             'pk':'pk_%(table_name)s'

#         },

#     )
#     type_annotation_map = {str:Text, datetime.datetime: DateTime(timezone=True)}


# class JarvisBase(Base):
    # metadata = MetaData(schema=os.environ.get("JARVIS_SCHEMA") or "public")
    





class DocumentModel(Base):
    __tablename__ = "documents"

    document_id: Mapped[uuid.UUID] = mapped_column(
        PG_UUID(as_uuid=True), primary_key=True, default= uuid.uuid4
    )
    id: Mapped[str] = mapped_column(Text, nullable=False)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    authors: Mapped[list[str]] = mapped_column(Text, nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    link: Mapped[str] = mapped_column(Text, nullable=False)
    publication_date: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    updated_date: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    primary_category: Mapped[str] = mapped_column(Text, nullable=False)
    secondary_categories: Mapped[list[str]] = mapped_column(Text, nullable=True)
    document_type: Mapped[str] = mapped_column(Text, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
