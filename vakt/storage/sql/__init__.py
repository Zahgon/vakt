"""
SQL Storage for Policies.
"""

import logging

from sqlalchemy import and_, or_, literal, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm.exc import FlushError

from .model import PolicyModel, PolicyActionModel, PolicyResourceModel, PolicySubjectModel
from ..abc import Storage
from ...checker import StringExactChecker, StringFuzzyChecker, RegexChecker, RulesChecker
from ...exceptions import PolicyExistsError, UnknownCheckerType
from ...policy import TYPE_STRING_BASED, TYPE_RULE_BASED


log = logging.getLogger(__name__)


class SQLStorage(Storage):
    """Stores all policies in SQL Database"""

    def __init__(self, scoped_session):
        """
            Initialize SQL Storage

            :param scoped_session: SQL Alchemy scoped session
        """
        self.session = scoped_session
        self.dialect = self.session.bind.engine.dialect.name

    def add(self, policy):
        pass

    def get(self, uid):
        pass

    def get_all(self, limit, offset):
        pass

    def find_for_inquiry(self, inquiry, checker=None):
        pass

    def update(self, policy):
        pass

    def delete(self, uid):
        pass

    def _get_filtered_cursor(self, inquiry, checker):
        """
            Returns cursor with proper query-filter based on the checker type.
        """
        pass

    def _supports_regex_operator(self):
        """
        Does database support regex operator?
        """
        pass

    def _regex_operation(self, left, right):
        """
        Get database-specific regex operation.
        Don't forget to check if there is a support for regex operator before using it.
        """
        pass
