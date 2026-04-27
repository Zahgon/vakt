"""
Memory storage for Policies.
"""

import threading
import logging

from ..storage.abc import Storage
from ..exceptions import PolicyExistsError


log = logging.getLogger(__name__)


class MemoryStorage(Storage):
    """Stores all policies in memory"""

    def __init__(self):
        self.policies = {}
        self.lock = threading.Lock()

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
