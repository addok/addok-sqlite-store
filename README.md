# addok-sqlite-store

An [addok](https://github.com/addok/addok) plugin to store the documents in SQLite, instead of Redis.

## What it does

By default, addok keeps everything in Redis, so in memory: the index, and the documents it returns.
With this plugin, the documents are in a file, and Redis only has the index. With all the addresses in
France, Redis needs about 4 GB of memory instead of 6.

Each search reads documents from this file: put it on a fast disk (SSD or NVMe).

## Installation

    pip install addok-sqlite-store

## Configuration

Add this to the [configuration file](https://addok.readthedocs.io/en/latest/config/) of addok:

```python
DOCUMENT_STORE_PYPATH = 'addok_sqlite_store.SQLiteStore'
SQLITE_DB_PATH = '/path/to/addok.db'
```

`SQLITE_DB_PATH` is where the file is created. Give the whole path: the default one, `addok.db`, is in
the directory where addok is started, so addok does not find its documents when it is started from
another one.

Both can also be environment variables:

    export ADDOK_DOCUMENT_STORE_PYPATH=addok_sqlite_store.SQLiteStore
    export ADDOK_SQLITE_DB_PATH=/path/to/addok.db

The documents that are already in Redis are not moved. If you have imported data, run `addok reset`
**before** you change the configuration, then import it again.

## More

- [Changelog](https://github.com/addok/addok-sqlite-store/blob/main/CHANGELOG.md)
- [Documentation of addok](https://addok.readthedocs.io/en/latest/)
- Ask a question on the [forum](https://forum.geocommuns.fr/c/adresses/addok-le-geocodeur/17), in
  French or in English
- Report a problem in the [issues of addok](https://github.com/addok/addok/issues)

addok-sqlite-store is released under the MIT License.
