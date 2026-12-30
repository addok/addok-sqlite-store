## 1.2.0 (2026-12-30)

### Breaking changes

- Drop Python 3.9 support (end of life since October 2025) (#[11](https://github.com/addok/addok-sqlite-store/pull/11))

### Changes

- Fix the import of a file that deletes or updates several documents: it failed, or never ended (#[10](https://github.com/addok/addok-sqlite-store/pull/10))

## 1.1.0 (2025-11-01)

### Breaking changes

- The plugin is no longer used as soon as it is installed: set `DOCUMENT_STORE_PYPATH` to `'addok_sqlite_store.SQLiteStore'`. Without it, the documents go to Redis (#[9](https://github.com/addok/addok-sqlite-store/pull/9))

### New features

- `ADDOK_SQLITE_DB_PATH` sets the path of the database, like the other settings of addok. `SQLITE_DB_PATH` still works (#[9](https://github.com/addok/addok-sqlite-store/pull/9))

### Changes

- `addok reset` deletes the right file when its path comes from the environment (#[9](https://github.com/addok/addok-sqlite-store/pull/9))
- Require Python 3.9 or later (#[8](https://github.com/addok/addok-sqlite-store/pull/8))
- The license is now MIT, instead of WTFPL (#[8](https://github.com/addok/addok-sqlite-store/pull/8))

## 1.0.1 (2022-10-22)

### New features

- The path of the database can be set in the environment, with `SQLITE_DB_PATH` (#[6](https://github.com/addok/addok-sqlite-store/pull/6))

## 1.0.0 (2017-04-18)

First version, for addok 1.0.
