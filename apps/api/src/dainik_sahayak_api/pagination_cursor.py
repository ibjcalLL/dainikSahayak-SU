"""Integrity-protected, query-scoped pagination cursors."""
from __future__ import annotations
import base64, hashlib, hmac, json, re, unicodedata
_TOKEN = re.compile(r"^[A-Za-z0-9_-]{1,512}$", re.ASCII)
_MAX_OFFSET = 100000

def _secret(secret: bytes) -> bytes:
    if not isinstance(secret, bytes) or len(secret) < 32: raise ValueError("cursor secret must contain at least 32 bytes")
    return secret

def _scope(value: str) -> str:
    if not isinstance(value, str) or not value or len(value) > 256:
        raise ValueError("cursor scope must be a bounded non-empty string")
    normalized = unicodedata.normalize("NFC", value)
    if any(unicodedata.category(char) in {"Cc", "Cf", "Cs"} for char in normalized):
        raise ValueError("cursor scope cannot contain control or invisible formatting characters")
    return normalized

def encode_page_cursor(*, offset: int, scope: str, secret: bytes) -> str:
    secret=_secret(secret)
    scope=_scope(scope)
    if isinstance(offset,bool) or not isinstance(offset,int) or not 0<=offset<=_MAX_OFFSET: raise ValueError("cursor offset is outside the permitted range")
    payload=json.dumps({"v":1,"o":offset,"s":scope},ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
    signature=hmac.new(secret,payload,hashlib.sha256).digest()
    return base64.urlsafe_b64encode(payload+signature).rstrip(b"=").decode("ascii")

def decode_page_cursor(*, token: str, scope: str, secret: bytes) -> int:
    secret=_secret(secret)
    scope=_scope(scope)
    if not isinstance(token,str) or not _TOKEN.fullmatch(token): raise ValueError("cursor token is malformed")
    try:
        raw=base64.urlsafe_b64decode(token+"="*(-len(token)%4))
        canonical=base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")
        if not hmac.compare_digest(canonical, token): raise ValueError("non-canonical encoding")
        if len(raw)<=32: raise ValueError("truncated cursor")
        payload,signature=raw[:-32],raw[-32:]
        if not hmac.compare_digest(signature,hmac.new(secret,payload,hashlib.sha256).digest()): raise ValueError("invalid signature")
        data=json.loads(payload)
        canonical_payload = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
        if not hmac.compare_digest(canonical_payload, payload):
            raise ValueError("non-canonical cursor payload")
    except (ValueError,UnicodeDecodeError,json.JSONDecodeError) as error: raise ValueError("cursor token is invalid") from error
    if not isinstance(data,dict) or set(data)!={"v","o","s"}: raise ValueError("cursor payload schema is invalid")
    offset=data["o"]
    if isinstance(data["v"], bool) or not isinstance(data["v"], int) or data["v"] != 1 or isinstance(offset,bool) or not isinstance(offset,int): raise ValueError("cursor payload version or offset is invalid")
    if not 0<=offset<=_MAX_OFFSET or data["s"]!=scope: raise ValueError("cursor does not match the requested page scope")
    return offset
