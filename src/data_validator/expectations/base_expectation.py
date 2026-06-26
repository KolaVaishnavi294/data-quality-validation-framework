from abc import ABC, abstractmethod

class BaseExpectation(ABC):

    def __init__(self, kwargs):
        self.kwargs = kwargs

    @abstractmethod
    def validate(self, df):
        pass