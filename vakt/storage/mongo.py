"""
MongoDB Storage and Migrations for Policies.
"""

import logging
import copy
from abc import ABCMeta

import bson.json_util as b_json
import pymongo
from pymongo.errors import DuplicateKeyError
import jsonpickle.tags

from ..storage.abc import Storage
from ..storage.migration import Migration, MigrationSet
from ..exceptions import PolicyExistsError, UnknownCheckerType, Irreversible
from ..policy import Policy
from ..rules.base import Rule
from ..checker import StringExactChecker, StringFuzzyChecker, RegexChecker, RulesChecker
from ..policy import TYPE_STRING_BASED, TYPE_RULE_BASED
from ..parser import compile_regex


DEFAULT_COLLECTION = 'vakt_policies'
DEFAULT_MIGRATION_COLLECTION = 'vakt_policies_migration_version'

log = logging.getLogger(__name__)


class MongoStorage(Storage):
    """Stores all policies in MongoDB"""

    def __init__(self, client, db_name, collection=DEFAULT_COLLECTION):
        self.client = client
        self.database = self.client[db_name]
        self.collection = self.database[collection]
        self.db_server_version = tuple(map(int, client.server_info()['version'].split('.')))
        self.condition_fields = [
            'actions',
            'subjects',
            'resources',
        ]
        self.condition_field_compiled_name = lambda x: '%s_compiled_regex' % x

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

    def _create_filter(self, inquiry, checker):
        """
        Returns proper query-filter based on the checker type and a flag that marks whether aggregation should be used
        """
        pass

    def __string_query_on_conditions(self, operator, inquiry):
        """
        Construct MongoDB query for string-based Checkers.
        """
        pass

    def __regex_query_on_conditions(self, inquiry):
        """
        Construct MongoDB query for RegexChecker.
        """
        pass

    def __prepare_doc(self, policy):
        """
        Prepare Policy object as a document for insertion.
        """
        pass

    def __prepare_from_doc(self, doc):
        """
        Prepare Policy object as a return from MongoDB.
        """
        pass

    def __feed_policies(self, cursor):
        """
        Yields Policies from the given cursor.
        """
        pass


##############
# Migrations #
##############

class MongoMigrationSet(MigrationSet):
    """
    Migrations Collection for MongoStorage
    """
    def __init__(self, storage, collection=DEFAULT_MIGRATION_COLLECTION):
        self.storage = storage
        self.collection = self.storage.database[collection]
        self.key = 'version'
        self.filter = {'_id': 'migration_version'}

    def migrations(self):
        pass

    def save_applied_number(self, number):
        pass

    def last_applied(self):
        pass


class MongoMigration(Migration, metaclass=ABCMeta):
    """
    Mongo DB migration abstract base class
    """
    def _each_doc(self, processor):
        """
        Iterate each doc in the DB and run processor function with it
        """
        pass


class Migration0To1x1x0(MongoMigration):
    """
    Migration between versions 0 and 1.1.0
    """

    def __init__(self, storage):
        self.storage = storage
        self.index_name = lambda i: i + '_idx'
        self.multi_key_indices = [
            'actions',
            'subjects',
            'resources',
        ]

    @property
    def order(self):
        pass

    def up(self):
        # MongoDB automatically creates a multikey index if any indexed field is an array;
        # https://docs.mongodb.com/manual/core/index-multikey/#create-multikey-index
        pass

    def down(self):
        pass


class Migration1x1x0To1x1x1(MongoMigration):
    """
    Migration between versions 1.1.0 and 1.1.1
    """

    def __init__(self, storage):
        self.storage = storage
        self._type_marker = jsonpickle.tags.OBJECT

    @property
    def order(self):
        pass

    def up(self):
        pass

    def down(self):
        pass


class Migration1x1x1To1x2x0(MongoMigration):
    """
    Migration between versions 1.1.1 and 1.2.0.
    What it does:
    - Adds index for `type` field
    - Updates Policies to:
        - have an appropriate type (all existing policies will become of a string-based type)
        - have 'context' attribute instead of 'rules' attribute
    """

    def __init__(self, storage):
        self.storage = storage
        self.type_field = 'type'
        self.type_index = 'type_idx'
        self.rules_rename = {
            'vakt.rules.string.StringEqualRule': 'vakt.rules.string.Equal',
            'vakt.rules.string.RegexMatchRule': 'vakt.rules.string.RegexMatch',
            'vakt.rules.string.StringPairsEqualRule': 'vakt.rules.string.PairsEqual',
            'vakt.rules.net.CIDRRule': 'vakt.rules.net.CIDR',
            'vakt.rules.inquiry.SubjectEqualRule': 'vakt.rules.inquiry.SubjectEqual',
            'vakt.rules.inquiry.ActionEqualRule': 'vakt.rules.inquiry.ActionEqual',
            'vakt.rules.inquiry.ResourceInRule': 'vakt.rules.inquiry.ResourceIn',
        }

    @property
    def order(self):
        pass

    def up(self):
        pass

    def down(self):
        pass


class Migration1x2x0To1x4x0(MongoMigration):
    """
    Migration between versions 1.2.0 and 1.4.0.
    What it does:
    - Adds special fields for each string-based policy that are needed for regex DB-side checks.
    - Adds indices for *_compiled_regex fields in string-based polices
    """

    def __init__(self, storage):
        self.storage = storage
        self.index_name = lambda i: i + '_idx'
        self.multi_key_indices = map(
            self.storage.condition_field_compiled_name,
            [
                'actions',
                'subjects',
                'resources',
            ]
        )

    @property
    def order(self):
        pass

    def up(self):
        # create indices
        pass

    def down(self):
        pass
