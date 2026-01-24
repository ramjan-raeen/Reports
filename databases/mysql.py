from databases import Database

class MySQLDatabse(Database):
    def __init__(self, config):
        self.comfig = config

    def _connect(self):
        pass

    def execute(self, query, params):
        self._connect()
        pass

    def close(self):
        pass