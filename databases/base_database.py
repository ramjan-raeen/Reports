from abc import ABC, abstractmethod

class Database:
    @abstractmethod
    def execute(self, query, params):
        pass

    
    @abstractmethod
    def close(self):
        pass