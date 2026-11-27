from sqlalchemy import Column, ForeignKey, Integer, JSON, String, Table

from core.db import metadata

DEFAULT_MODEL = '内置v1'

gauge_models = Table('gauge_models', metadata,
    Column('gauge', String(160), ForeignKey('roof_gauges.code'), primary_key=True),
    Column('active', String(64), nullable=False),
    Column('labels_revision', Integer, nullable=False),
)

model_candidates = Table('model_candidates', metadata,
    Column('code', String(64), primary_key=True),
    Column('gauge', String(160), ForeignKey('roof_gauges.code'), nullable=False),
    Column('params', JSON, nullable=False),
    Column('baseline', Integer, nullable=False),
    Column('token', String(64), nullable=False, unique=True),
)
