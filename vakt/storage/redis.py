"""
Redis storage for Policies.
"""

import logging
import pickle
import itertools

from ..storage.abc import Storage
from ..policy import Policy
from ..exceptions import PolicyExistsError


log = logging.getLogger(__name__)

DEFAULT_COLLECTION = 'vakt_policies'


class JSONSerializer:
    """
    Serializes/de-serializes policies to JSON for Redis storage
    """
    @staticmethod
    def serialize(policy):
        pass

    @staticmethod
    def deserialize(data):
        pass


class PickleSerializer:
    """
    Serializes/de-serializes policies Python pickle representation for Redis storage
    """
    def __init__(self, *args, **kwargs):
        """
        Use args and kwargs to pass them to customized pickle module calls.
        """
        self.args = args
        self.kwargs = kwargs

    def serialize(self, policy):
        pass

    def deserialize(self, data):
        pass


class RedisStorage(Storage):
    """
    Stores Policies in Redis.

    Stores all policies in a single hash whose name is a `collection` argument.
    Each filed in this hash is a Policy's UID and the value of this key is a serialized Policy representation.
    """

    class Scripts:
        """
        Helper class to register and store Redis Lua scripts.
        """
        def __init__(self, client):
            self.updater = client.register_script("""
                local exists = redis.call('HEXISTS', KEYS[1], ARGV[1])
                if exists == 1 then
                    return redis.call('HSET', KEYS[1], ARGV[1], ARGV[2])
                end
                return 0
                """)

    def __init__(self, client, collection=DEFAULT_COLLECTION, serializer=None):
        self.client = client
        self.collection = collection
        self.sr = serializer
        self.scripts = self.Scripts(client)
        if serializer is None:
            self.sr = PickleSerializer()

    def add(self, policy):
        pass

    def get(self, uid):
        pass

    def get_all(self, limit, offset):
        # According to docs https://redis.io/commands/scan#the-count-option
        # Redis doesn't guarantee the exact number of elements returned,
        # so we opt to fetching all data and manual slicing on the client side.
        pass

    def find_for_inquiry(self, inquiry, checker=None):
        pass

    def update(self, policy):
        pass

    def delete(self, uid):
        pass

    def __feed_policies(self, data):
        """
        Yields Policies from the given cursor.
        """
        pass
