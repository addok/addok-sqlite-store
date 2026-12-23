import os
import tempfile


def pytest_configure():
    # config.SQLITE_DB_PATH would be replaced by the default of the plugin,
    # addok.db in the current directory, and the tests empty their database.
    path = os.path.join(tempfile.mkdtemp(), 'addok_test.db')
    os.environ['ADDOK_SQLITE_DB_PATH'] = path

    from addok import hooks
    import addok_sqlite_store
    from addok.config import config
    config.DOCUMENT_STORE_PYPATH = 'addok_sqlite_store.SQLiteStore'
    hooks.register(addok_sqlite_store)


def pytest_runtest_teardown():
    from addok.ds import DS
    with DS.conn as conn:  # Commit, or the last rows stay for the next run.
        conn.execute('DELETE FROM addok')
