import json

from sqlalchemy import Column, Integer, SmallInteger, String, ForeignKey, Text, JSON, Boolean
from sqlalchemy.orm import declarative_base, relationship

from ...policy import Policy, ALLOW_ACCESS, DENY_ACCESS, TYPE_STRING_BASED
from ...rules.base import Rule
from ...parser import compile_regex

Base = declarative_base()


class PolicySubjectModel(Base):
    """Storage model for policy subjects"""

    __tablename__ = 'vakt_policy_subjects'

    id = Column(Integer, primary_key=True)
    uid = Column(String(255), ForeignKey('vakt_policies.uid', ondelete='CASCADE'))
    subject = Column(JSON(), comment='JSON value for rule-based policies')
    subject_string = Column(String(255), index=True, comment='Initial string value for string-based policies')
    subject_regex = Column(String(520),
                           index=True,
                           comment='Regexp from initial string value for string-based policies')


class PolicyResourceModel(Base):
    """Storage model for policy resources"""

    __tablename__ = 'vakt_policy_resources'

    id = Column(Integer, primary_key=True)
    uid = Column(String(255), ForeignKey('vakt_policies.uid', ondelete='CASCADE'))
    resource = Column(JSON(), comment='JSON value for rule-based policies')
    resource_string = Column(String(255), index=True, comment='Initial string value for string-based policies')
    resource_regex = Column(String(520),
                            index=True,
                            comment='Regexp from initial string value for string-based policies')


class PolicyActionModel(Base):
    """Storage model for policy actions"""

    __tablename__ = 'vakt_policy_actions'

    id = Column(Integer, primary_key=True)
    uid = Column(String(255), ForeignKey('vakt_policies.uid', ondelete='CASCADE'))
    action = Column(JSON(), comment='JSON value for rule-based policies')
    action_string = Column(String(255), index=True, comment='Initial string value for string-based policies')
    action_regex = Column(String(520),
                          index=True,
                          comment='Regexp from initial string value for string-based policies')


class PolicyModel(Base):
    """Storage model for policy"""

    __tablename__ = 'vakt_policies'

    uid = Column(String(255), primary_key=True)
    type = Column(SmallInteger)
    description = Column(Text())
    effect = Column(Boolean())
    context = Column(JSON())
    subjects = relationship(PolicySubjectModel, passive_deletes=True, lazy='joined')
    resources = relationship(PolicyResourceModel, passive_deletes=True, lazy='joined')
    actions = relationship(PolicyActionModel, passive_deletes=True, lazy='joined')

    @classmethod
    def from_policy(cls, policy):
        """
            Instantiate from policy object

            :param policy: object of type policy
        """
        pass

    def update(self, policy):
        """
            Update object attributes to match given policy

            :param policy: object of type policy
        """
        pass

    def to_policy(self):
        """
            Create a policy object

            :return: object of type `Policy`
        """
        pass

    @classmethod
    def _save(cls, policy, model):
        """
            Helper to create PolicyModel from Policy object for add and update operations.

            :param policy: object of type Policy
            :param model: object of type PolicyModel
        """
        pass

    @classmethod
    def _policy_element_to_db(cls, policy, el):
        pass

    @classmethod
    def _policy_element_from_db(cls, policy_type, element_json, element_string):
        pass
