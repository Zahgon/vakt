"""
Migration utilities for Storage Migrations
"""

from abc import ABCMeta, abstractmethod
import logging


log = logging.getLogger(__name__)


class Migration(metaclass=ABCMeta):
    """
    Manager for maintaining various migration actions of the storage: schema, indices, etc
    """

    @property
    @abstractmethod
    def order(self):
        """ Number of this migration in the row of migrations """
        pass

    @abstractmethod
    def up(self):
        """ Migrate DB schema up """
        pass

    @abstractmethod
    def down(self):
        """ Migrate DB schema down """
        pass


class MigrationSet(metaclass=ABCMeta):
    """
    Collection of migrations.
    """

    @abstractmethod
    def migrations(self):
        """
        Get migrations. Subclasses should defile a list of storage migrations here
        """
        return []

    @abstractmethod
    def save_applied_number(self, number):
        """
        Save the last applied up migration number
        """
        pass

    @abstractmethod
    def last_applied(self):
        """
        Number of the last migration that was applied up
        """
        pass

    def _get_migrations(self, number=None, reverse=False):
        """
        Get all sorted migrations or a migration by number
        """
        pass

    def up(self, number=None):
        """
        Runs migrations up. If number was specified, runs particular migration from the set
        """
        pass

    def down(self, number=None):
        """
        Runs migrations down. If number was specified, runs particular migration from the set
        """
        pass


class Migrator:
    """
    Migrations executor. Just pass a desired set of migrations to it and run up/down.
    If number was specified, runs particular migration
    """
    def __init__(self, migration_set):
        self.migration_set = migration_set

    def up(self, number=None):
        """
        Runs up of a MigrationSet
        """
        pass

    def down(self, number=None):
        """
        Runs down of a MigrationSet
        """
        pass
