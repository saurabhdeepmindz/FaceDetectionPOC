"""
@file    __init__.py
@module  usage
@author  Deepmindz
@version 0.1.0
@status  built
"""
# The public door of the library: what other code may use.
from libs.usage.repositories.usage_counter.database import UsageCounterDatabaseRepository

__all__ = ['UsageCounterDatabaseRepository']
