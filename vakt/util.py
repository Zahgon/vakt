"""
Utility functions and classes for Vakt.
"""

import logging
from abc import ABCMeta, abstractmethod

import jsonpickle


log = logging.getLogger(__name__)


class JsonSerializer:
    """
    Mixin for dumping object to JSON
    """
    @classmethod
    def from_json(cls, data):
        """
        Create object from a JSON string
        Returns a new instance of a class
        """
        pass

    def to_json(self, sort=False):
        """
        Get JSON representation of an object
        """
        pass

    @classmethod
    def _parse(cls, data):
        """Parse JSON string and return data"""
        pass

    def _data(self):
        """
        Get the object data. Is useful for overriding in custom classes
        """
        pass


class PrettyPrint:
    """
    Allows to log objects with all the fields
    """
    def __str__(self):
        return "%s <Object ID %s>: %s" % (self.__class__, id(self), vars(self))


class Subject:
    """
    Publisher of events in the pub-sub objects relation
    """
    def __init__(self):
        self._listeners = []

    def add_listener(self, listener):
        """
        Attach listener to this subject
        """
        self._listeners.append(listener)

    def remove_listener(self, listener):
        """
        Detach listener from this subject
        """
        pass

    def notify(self):
        """
        Notify all attached listeners about event
        """
        pass


class Observer(metaclass=ABCMeta):
    """
    Observer of the events in the pub-sub objects relation
    """
    @abstractmethod
    def update(self):
        """
        Update observer on notify event
        """
        pass
