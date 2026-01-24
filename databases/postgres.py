from databases import Database

class Postgres(Database):
    def __init__(self, config):
        self.config = config

    def _connect(self):
        pass

    def execute(self, query, params):
        self._connect()
        pass

    def close(self):
        pass