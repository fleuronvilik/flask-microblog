from flask import current_app

def add_to_index(index, record):
    if current_app.elasticsearch is None:
        return
    payload = {}
    for field in record.__searchable__:
        payload[field] = getattr(record, field)

    current_app.elasticsearch.index(index=index, id=record.id, document=payload)

def remove_from_index(index, record):
    if current_app.elasticsearch is None:
        return
    current_app.elasticsearch.delete(index=index, id=record.id)

def query_index(index, query, page, per_page):
    if current_app.elasticsearch is None:
        return [], 0
    search = current_app.elasticsearch.search(
        index=index,
        query={'multi_match': {'query': query, 'fields': ['*']}},
        from_=(page - 1) * per_page,
        size=per_page
    )
    ids = [hit['_id'] for hit in search['hits']['hits']]
    return ids, search['hits']['total']['value']
