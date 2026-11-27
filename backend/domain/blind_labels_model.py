from sqlalchemy import Column, ForeignKey, String, Table

from core.db import metadata


blind_labels = Table('blind_labels', metadata,
    Column('code', String(64), primary_key=True),
    Column('window_code', String(160), ForeignKey('weight_windows.code'), nullable=False, unique=True),
    Column('label', String(160), nullable=False),
)
