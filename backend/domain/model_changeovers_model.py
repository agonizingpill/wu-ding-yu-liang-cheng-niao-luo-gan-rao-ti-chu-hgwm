from sqlalchemy import Column, ForeignKey, String, Table

from core.db import metadata


model_changeovers = Table('model_changeovers', metadata,
    Column('code', String(64), primary_key=True),
    Column('gauge', String(160), ForeignKey('roof_gauges.code'), nullable=False),
    Column('candidate', String(64), ForeignKey('model_candidates.code'), nullable=False),
    Column('trial', String(64), ForeignKey('model_trials.code'), nullable=False, unique=True),
    Column('from_model', String(64), nullable=False),
    Column('to_model', String(64), nullable=False),
)
