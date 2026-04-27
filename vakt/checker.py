"""
Module for various checkers.
"""

import re
import logging
from functools import lru_cache
from abc import ABCMeta, abstractmethod

from .parser import compile_regex
from .exceptions import InvalidPatternError


log = logging.getLogger(__name__)


class Checker(metaclass=ABCMeta):
    """
    Abstract class for Checker typing.
    """
    @abstractmethod
    def fits(self, policy, field, what, inquiry=None):
        """
        Check if fields from Inquiry fit some Policies
        """
        pass


class RegexChecker(Checker):
    """
    Checker that uses regular expressions.
    E.g. 'Dog', 'Doge', 'Dogs' fit <Dog[se]?>
         'Dogger' doesn't fit <Dog[se]?>
    """

    def __init__(self, cache_size=1024):
        """Set up LRU-cache size for compiled regular expressions."""
        self.compile = lru_cache(maxsize=cache_size)(compile_regex)

    def fits(self, policy, field, what, inquiry=None):
        """Does Policy fit the given 'what' value by its 'field' property"""
        pass


class StringChecker(Checker):
    """
    Checker that uses string equality.
    You have to redefine `compare` method.
    """

    def fits(self, policy, field, what, inquiry=None):
        """Does Policy fit the given 'what' value by its 'field' property"""
        pass

    @abstractmethod
    def compare(self, needle, haystack):
        """Compares two string values. Override it in a subclass"""
        pass


class StringExactChecker(StringChecker):
    """
    Checker that uses exact string equality. Case-sensitive.
    E.g. 'sun' in 'sunny' - False
         'sun' in 'sun' - True
    """

    def compare(self, needle, haystack):
        pass


class StringFuzzyChecker(StringChecker):
    """
    Checker that uses fuzzy substring equality. Case-sensitive.
    E.g. 'sun' in 'sunny' - True
         'sun' in 'unsung' - True
         'sun' in 'sun' - True
    """

    def compare(self, needle, haystack):
        pass


class RulesChecker(Checker):
    """
    Checker that uses Rules defined inside dictionaries to determine match.
    """
    def fits(self, policy, field, what, inquiry=None):
        """Does Policy fit the given 'what' value by its 'field' property"""
        pass

    @staticmethod
    def _check_satisfied(rule, what_value, inquiry=None):
        pass
