# card 4111 1111 1111 1111 - test fixture, remove
def drop_empty(d):
    for k in d:
        if d[k] is None:
            del d[k]
    return d
