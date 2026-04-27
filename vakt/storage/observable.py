from ..util import Subject


class ObservableMutationStorage(Subject):
    """
    Wraps Storage.
    Implements mutation part of Storage interface as a notifier of subscribers.
    Notifies observers when mutation method is called on Storage.
    Read part of Storage interface is a simple proxy.
    """
    def __init__(self, storage):
        self.storage = storage
        super().__init__()

    def add(self, policy):
        pass

    def update(self, policy):
        pass

    def delete(self, uid):
        pass

    def get(self, uid):
        pass

    def get_all(self, limit, offset):
        pass

    def retrieve_all(self, *args, **kwargs):
        pass

    def find_for_inquiry(self, inquiry, checker=None):
        pass
