import pytest

from dainik_sahayak_api.cursor_pagination import paginate_with_cursor

SECRET = b"cursor-pagination-test-secret-material"


def test_cursor_pagination_walks_snapshot_without_duplicates_or_skips():
    values = list(range(7))
    first = paginate_with_cursor(values, limit=3, scope="modules:all", secret=SECRET)
    second = paginate_with_cursor(values, limit=3, scope="modules:all", secret=SECRET, cursor=first.next_cursor)
    third = paginate_with_cursor(values, limit=3, scope="modules:all", secret=SECRET, cursor=second.next_cursor)
    assert first.items == (0, 1, 2)
    assert second.items == (3, 4, 5)
    assert third.items == (6,)
    assert first.total == second.total == third.total == 7
    assert first.has_more and second.has_more and not third.has_more
    assert third.next_cursor is None


def test_cursor_pagination_rejects_cursor_reuse_for_another_query_scope():
    first = paginate_with_cursor([1, 2, 3], limit=1, scope="modules:all", secret=SECRET)
    with pytest.raises(ValueError, match="scope"):
        paginate_with_cursor([1, 2, 3], limit=1, scope="modules:active", secret=SECRET, cursor=first.next_cursor)


@pytest.mark.parametrize("limit", [0, 101, True, 1.5])
def test_cursor_pagination_rejects_invalid_page_limits(limit):
    with pytest.raises(ValueError):
        paginate_with_cursor([1], limit=limit, scope="modules", secret=SECRET)


def test_cursor_pagination_rejects_missing_or_weak_secrets():
    with pytest.raises(ValueError, match="32 bytes"):
        paginate_with_cursor([1, 2], limit=1, scope="modules", secret=b"short")


def test_cursor_pagination_has_no_cursor_for_empty_or_final_pages():
    empty = paginate_with_cursor([], limit=10, scope="empty", secret=SECRET)
    final = paginate_with_cursor([1], limit=10, scope="single", secret=SECRET)
    assert empty.items == () and empty.next_cursor is None and not empty.has_more
    assert final.items == (1,) and final.next_cursor is None and not final.has_more


@pytest.mark.parametrize("max_limit", [0, -1, 101, True, 1.5])
def test_cursor_pagination_rejects_invalid_or_unbounded_maximum_limits(max_limit):
    with pytest.raises(ValueError, match="max_limit"):
        paginate_with_cursor([1], limit=1, scope="modules", secret=SECRET, max_limit=max_limit)


@pytest.mark.parametrize("items", ["abc", b"abc", bytearray(b"abc"), iter([1, 2])])
def test_cursor_pagination_rejects_non_snapshot_or_text_sequences(items):
    with pytest.raises(ValueError, match="non-text sequence"):
        paginate_with_cursor(items, limit=2, scope="modules", secret=SECRET)


@pytest.mark.parametrize("scope,secret", [("bad" + chr(10) + "scope", SECRET), ("modules", b"short")])
def test_cursor_pagination_validates_configuration_on_terminal_empty_page(scope, secret):
    with pytest.raises(ValueError):
        paginate_with_cursor([], limit=10, scope=scope, secret=secret)


def test_cursor_pagination_rejects_signed_offset_beyond_snapshot():
    from dainik_sahayak_api.pagination_cursor import encode_page_cursor

    cursor = encode_page_cursor(offset=4, scope="modules", secret=SECRET)
    with pytest.raises(ValueError, match="beyond the supplied snapshot"):
        paginate_with_cursor([1, 2, 3], limit=2, scope="modules", secret=SECRET, cursor=cursor)
