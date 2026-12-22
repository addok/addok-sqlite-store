import json
import sqlite3

import pytest
from addok.batch import process_documents
from addok.ds import DS, get_document


def index_document(doc):
    process_documents(json.dumps(doc))


def deindex_document(_id):
    process_documents(json.dumps({'_id': _id, '_action': 'delete'}))


doc = {
    'id': 'xxxx',
    '_id': 'yyyy',
    'type': 'street',
    'name': ['Vernou-la-Celle-sur-Seine', 'Vernou'],
    'city': 'Paris',
    'lat': '49.32545',
    'lon': '4.2565'
}


def test_index_document():
    index_document(doc)
    with DS.conn as conn:
        assert conn.execute('SELECT * from addok').fetchone()[0] == 'd|yyyy'


def test_reindex_document_should_replace():
    index_document(doc)
    doc2 = doc.copy()
    doc2['name'] = 'Another name'
    index_document(doc2)
    assert get_document(b'd|yyyy')['name'] == 'Another name'


def test_fetch_document():
    index_document(doc)
    id_ = b'd|yyyy'
    assert list(DS.fetch(id_))[0][0] == id_


def test_add_document():
    data = ('d|yyyy', b'123')
    DS.upsert(data)
    with DS.conn as conn:
        assert conn.execute('SELECT * from addok').fetchone() == data


def test_remove_document():
    data = ('d|yyyy', b'123')
    DS.upsert(data)
    DS.remove(data[0])
    with DS.conn as conn:
        assert conn.execute('SELECT * from addok').fetchone() is None


def test_remove_several_documents():
    DS.upsert(('d|a', b'1'), ('d|b', b'2'), ('d|c', b'3'))
    DS.remove('d|a', 'd|b')
    with DS.conn as conn:
        assert conn.execute('SELECT key from addok').fetchall() == [('d|c',)]


@pytest.mark.parametrize('action, left', [('delete', []), ('update', ['New'] * 2)])
def test_several_actions_in_the_same_batch(action, left):
    ids = ['aaaa', 'bbbb']
    process_documents(*[json.dumps({**doc, '_id': id_}) for id_ in ids])
    process_documents(*[
        json.dumps({**doc, '_id': id_, 'name': 'New', '_action': action})
        for id_ in ids
    ])
    documents = [get_document(f'd|{id_}'.encode()) for id_ in ids]
    assert [d['name'] for d in documents if d] == left


@pytest.mark.parametrize('write, args', [
    (DS.upsert, ('d|yyyy',)),  # Neither is a (key, data) nor a key.
    (DS.remove, (object(),)),
], ids=['upsert', 'remove'])
def test_can_write_after_an_error(write, args):
    with pytest.raises(sqlite3.Error):
        write(*args)
    assert DS.lock.acquire(block=False), 'still locked'
    DS.lock.release()


def test_deindex_document():
    index_document(doc)
    deindex_document(doc['_id'])
    with DS.conn as conn:
        assert conn.execute('SELECT * from addok').fetchone() is None
