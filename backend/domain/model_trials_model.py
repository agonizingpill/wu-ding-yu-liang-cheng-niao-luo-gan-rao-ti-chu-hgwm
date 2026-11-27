from sqlalchemy import CheckConstraint, Column, ForeignKey, Integer, String, Table

from core.db import metadata


model_trials = Table('model_trials', metadata,
    Column('code', String(64), primary_key=True),
    Column('gauge', String(160), ForeignKey('roof_gauges.code'), nullable=False),
    Column('candidate', String(64), ForeignKey('model_candidates.code'), nullable=False),
    Column('revision', Integer, nullable=False),
    Column('false_deduct_old', Integer, nullable=False),
    Column('false_deduct_new', Integer, nullable=False),
    Column('miss_old', Integer, nullable=False),
    Column('miss_new', Integer, nullable=False),
    Column('token', String(64), nullable=False, unique=True),
    CheckConstraint('false_deduct_old >= 0'),
    CheckConstraint('false_deduct_new >= 0'),
    CheckConstraint('miss_old >= 0'),
    CheckConstraint('miss_new >= 0'),
)
