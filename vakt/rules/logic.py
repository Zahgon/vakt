"""
All Rules that are related to logic and composition:
and, or, not, is-true, is-false.
"""

import logging
from abc import ABCMeta, abstractmethod

from ..rules.base import Rule


log = logging.getLogger(__name__)


__all__ = [
    'Truthy',
    'Falsy',
    'And',
    'Or',
    'Not',
    'Any',
    'Neither',
]


class BooleanRule(Rule, metaclass=ABCMeta):
    """
    Boolean Rule that is satisfied when 'what' is evaluated to a boolean true/false.
    Its `satisfied` accepts:
     - a callable without arguments
     - non-callable
     - expressions
    """
    def satisfied(self, what, inquiry=None):
        pass

    @property
    @abstractmethod
    def val(self):
        """This should be overridden as a True/False getter property"""
        pass


class Truthy(BooleanRule):
    """
    Rule that is satisfied when 'what' is evaluated to a boolean 'true'.
    For example: subjects=[{'role': Truthy(), 'name': Eq('Jimmy')}]
    """
    @property
    def val(self):
        pass


class Falsy(BooleanRule):
    """
    Rule that is satisfied when 'what' is evaluated to a boolean 'false'.
    For example: subjects=[{'role': Falsy(), 'name': Eq('Jimmy')}]
    """
    @property
    def val(self):
        pass


class CompositionRule(Rule, metaclass=ABCMeta):
    """
    Abstract Rule that encompasses other Rules.
    """
    def __init__(self, *rules):
        for r in rules:
            if not isinstance(r, Rule):
                log.error("%s creation. Arguments should be of Rule class or it's derivatives", type(self).__name__)
                raise TypeError("Arguments should be of Rule class or it's derivatives")
        self.rules = rules


class And(CompositionRule):
    """
    Rule that is satisfied when all the rules it's composed of are satisfied.
    For example: subjects=[{'stars': And(Greater(50), Less(120)), 'name': Eq('Jimmy')}]
    """
    def satisfied(self, what, inquiry=None):
        pass


class Or(CompositionRule):
    """
    Rule that is satisfied when at least one of the rules it's composed of is satisfied.
    Uses short-circuit evaluation.
    For example: subjects=[{'stars': Or(Greater(50), Less(120)), 'name': Eq('Jimmy')}]
    """
    def satisfied(self, what, inquiry=None):
        pass


class Not(Rule):
    """
    Rule that negates another Rule.
    For example: subjects=[{'stars': Eq(555), 'name': Not(Eq('Jimmy'))}]
    """
    def __init__(self, rule):
        if not isinstance(rule, Rule):
            log.error("%s creation. Arguments should be of Rule class or it's derivatives", type(self).__name__)
            raise TypeError("Arguments should be of Rule class or it's derivatives")
        self.rule = rule

    def satisfied(self, what, inquiry=None):
        pass


class Any(Rule):
    """
    Rule that is always satisfied.
    For example: resources=[{'endpoint': Any(), 'method': Eq('POST')}]
    """

    def satisfied(self, what=None, inquiry=None):
        pass


class Neither(Rule):
    """
    Rule that always isn't satisfied.
    For example: resources=[{'endpoint': Neither(), 'method': Eq('GET')}]
    """

    def satisfied(self, what=None, inquiry=None):
        pass
