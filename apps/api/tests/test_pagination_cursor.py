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


@pytest.mark.parametrize("scope", ["module\nadmin", "module\u202eadmin", "module\u200badmin"])
def test_cursor_rejects_control_and_invisible_scope_characters(scope):
    with pytest.raises(ValueError, match="scope"):
        encode_page_cursor(offset=0, scope=scope, secret=SECRET)


def test_cursor_scope_is_unicode_normalized_for_stable_signatures():
    composed = encode_page_cursor(offset=3, scope="caf\u00e9", secret=SECRET)
    decomposed = encode_page_cursor(offset=3, scope="cafe\u0301", secret=SECRET)
    assert composed == decomposed


def test_cursor_decoder_rejects_boolean_version_even_though_true_equals_one():
    import base64
    import hashlib
    import hmac
    import json

    payload = json.dumps({"v": True, "o": 0, "s": "modules"}).encode()
    signature = hmac.new(SECRET, payload, hashlib.sha256).digest()
    token = base64.urlsafe_b64encode(payload + signature).rstrip(b"=").decode("ascii")
    with pytest.raises(ValueError, match="version or offset"):
        decode_page_cursor(token=token, scope="modules", secret=SECRET)



def test_cursor_rejects_noncanonical_base64url_pad_bits():
    token = encode_page_cursor(offset=1, scope="modules", secret=SECRET)
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"
    last = alphabet.index(token[-1])
    unused_bits = 4 if len(token) % 4 == 2 else 2 if len(token) % 4 == 3 else 0
    assert unused_bits > 0
    padding_mask = (1 << unused_bits) - 1
    alias = token[:-1] + alphabet[(last & ~padding_mask) | ((last + 1) & padding_mask)]
    with pytest.raises(ValueError, match="cursor token is invalid"):
        decode_page_cursor(token=alias, scope="modules", secret=SECRET)


def test_cursor_rejects_signed_noncanonical_json_with_duplicate_keys():
    import base64
    import hashlib
    import hmac

    payload = b'{"v":1,"o":0,"s":"modules","s":"modules"}'
    signature = hmac.new(SECRET, payload, hashlib.sha256).digest()
    token = base64.urlsafe_b64encode(payload + signature).rstrip(b"=").decode("ascii")
    with pytest.raises(ValueError, match="cursor token is invalid"):
        decode_page_cursor(token=token, scope="modules", secret=SECRET)
