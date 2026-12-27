import pytest
from dainik_sahayak_api.pagination_cursor import decode_page_cursor,encode_page_cursor
SECRET=b"test-only-cursor-secret-material-32-bytes"

def test_cursor_round_trip():
    token=encode_page_cursor(offset=120,scope="modules:q=leave",secret=SECRET)
    assert decode_page_cursor(token=token,scope="modules:q=leave",secret=SECRET)==120

def test_cursor_rejects_tampering():
    token=encode_page_cursor(offset=10,scope="modules",secret=SECRET)
    token=token[:-1]+("A" if token[-1]!="A" else "B")
    with pytest.raises(ValueError): decode_page_cursor(token=token,scope="modules",secret=SECRET)

def test_cursor_is_bound_to_query_scope():
    token=encode_page_cursor(offset=10,scope="modules",secret=SECRET)
    with pytest.raises(ValueError): decode_page_cursor(token=token,scope="capabilities",secret=SECRET)

@pytest.mark.parametrize("offset",[-1,100001,True,1.5])
def test_cursor_rejects_invalid_offsets(offset):
    with pytest.raises(ValueError): encode_page_cursor(offset=offset,scope="modules",secret=SECRET)

def test_cursor_requires_strong_secret():
    with pytest.raises(ValueError): encode_page_cursor(offset=0,scope="modules",secret=b"short")
