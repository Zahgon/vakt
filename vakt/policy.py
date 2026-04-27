"""
Namespace for a basic Policy class.
"""

import logging
import warnings
import copy

from .effects import ALLOW_ACCESS, DENY_ACCESS
from .exceptions import PolicyCreationError
from .util import JsonSerializer, PrettyPrint
from .rules.base import Rule


log = logging.getLogger(__name__)


# Types for Policies and Inquiries:
# String-based (simple strings, regexps)
TYPE_STRING_BASED = 1
# Rule-based definitions (Rules).
TYPE_RULE_BASED = 2


class Policy(JsonSerializer, PrettyPrint):
    """Represents a policy that regulates access and allowed actions of subjects
    over some resources under a set of context restrictions.
    """

    # Fields that affect Policy definition and further logic for `fit`.
    _definition_fields = ['subjects', 'resources', 'actions']

    def __init__(self, uid, subjects=(), effect=DENY_ACCESS, resources=(),
                 actions=(), context=None, rules=None, description=None):
        self.uid = uid
        self.subjects = subjects
        self.effect = effect or DENY_ACCESS
        self.resources = resources
        self.actions = actions
        # check for deprecated rules argument.
        # If both 'context' and 'rules' are present - 'context' wins
        if context is not None:
            pass
        elif rules:
            warnings.warn("'rules' argument will be removed in version 2.0. Use 'context' argument",
                          DeprecationWarning, stacklevel=2)
            context = rules
        else:
            context = {}
        self.context = context
        self.description = description
        self.type = None

    @classmethod
    def from_json(cls, data):
        pass

    def allow_access(self):
        """Does policy imply allow-access?"""
        pass

    @property
    def start_tag(self):
        """
        Policy expression start tag.
        Used for policies defined with regexp.
        """
        pass

    @property
    def end_tag(self):
        """
        Policy expression end tag.
        Used for policies defined with regexp.
        """
        pass

    def __setattr__(self, name, value):
        self._check_field_type(name, value)
        # Always calculate type. Even if type is set explicitly.
        calculated_type = self._calculate_type(name, value)
        object.__setattr__(self, name, value)
        # Dict assign eliminates recursion
        self.__dict__['type'] = calculated_type

    def _calculate_type(self, new_element_name, new_element_value):
        pass

    def _check_field_type(self, name, value):
        """Checks type of a field that defines Policy"""
        pass

    def _data(self):
        pass


class PolicyAllow(Policy):
    """
    Policy that has effect ALLOW_ACCESS by default.
    """
    def __init__(self, uid, subjects=(), resources=(), actions=(), context=None, description=None):
        super().__init__(uid, effect=ALLOW_ACCESS,
                         subjects=subjects, resources=resources,
                         actions=actions, context=context, description=description)


class PolicyDeny(Policy):
    """
    Policy that has effect DENY_ACCESS by default.
    """
    def __init__(self, uid, subjects=(), resources=(), actions=(), context=None, description=None):
        super().__init__(uid, effect=DENY_ACCESS,
                         subjects=subjects, resources=resources,
                         actions=actions, context=context, description=description)
