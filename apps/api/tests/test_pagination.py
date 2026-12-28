import pytest

from dainik_sahayak_api.pagination import paginate


def test_pagination_returns_immutable_page_and_next_offset():
    page = paginate(["a", "b", "c"], limit=2, offset=0)
    assert page.items == ("a", "b")
    assert page.total == 3
    assert page.has_more
    assert page.next_offset == 2


def test_last_and_empty_pages_have_no_next_offset():
    assert paginate([1, 2, 3], limit=2, offset=2).next_offset is None
    empty = paginate([], limit=10)
    assert empty.items == ()
    assert empty.total == 0
    assert not empty.has_more
    assert empty.next_offset is None


@pytest.mark.parametrize("kwargs", [
    {"limit": 0}, {"limit": 101}, {"offset": -1}, {"offset": 100001},
    {"limit": True}, {"offset": False}, {"max_limit": 0}, {"max_offset": -1},
])
def test_pagination_rejects_invalid_bounds(kwargs):
    with pytest.raises((TypeError, ValueError)):
        paginate([1, 2], limit=10, **kwargs)


@pytest.mark.parametrize("items", ["not-a-sequence", b"bytes", bytearray(b"x"), None])
def test_pagination_rejects_text_and_non_sequences(items):
    with pytest.raises(TypeError):
        paginate(items, limit=1)


def test_pagination_does_not_mutate_source():
    source = [1, 2, 3]
    page = paginate(source, limit=2)
    source.append(4)
    assert page.items == (1, 2)
    assert page.total == 3


@pytest.mark.parametrize("kwargs", [
    {"max_limit": 101}, {"max_limit": 1000},
    {"max_offset": 1_000_001}, {"max_offset": 10_000_000},
])
def test_pagination_rejects_resource_bounds_above_hard_ceilings(kwargs):
    with pytest.raises(ValueError, match="resource ceilings"):
        paginate([1, 2], limit=1, **kwargs)


def test_pagination_page_uses_an_immutable_snapshot_of_sequence_contents():
    source = [1, 2, 3]
    page = paginate(source, limit=2)
    source[:] = [9]
    assert page.items == (1, 2)
    assert page.total == 3
    assert page.next_offset == 2


def test_pagination_rejects_boolean_resource_ceiling_values():
    with pytest.raises((TypeError, ValueError)):
        paginate([1], limit=1, max_limit=True)
    with pytest.raises((TypeError, ValueError)):
        paginate([1], limit=1, max_offset=False)
