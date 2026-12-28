"""Bounded retry scheduling policy for offline-first sync workers."""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True, slots=True)
class RetryPolicy:
    max_attempts:int=8
    base_delay_seconds:int=2
    max_delay_seconds:int=300
    def __post_init__(self):
        values=(self.max_attempts,self.base_delay_seconds,self.max_delay_seconds)
        if any(isinstance(v,bool) or not isinstance(v,int) for v in values): raise TypeError("retry policy values must be integers")
        if not 1<=self.max_attempts<=20: raise ValueError("max_attempts must be between 1 and 20")
        if not 1<=self.base_delay_seconds<=3600: raise ValueError("base delay must be between 1 and 3600")
        if not self.base_delay_seconds<=self.max_delay_seconds<=86400: raise ValueError("max delay must be between base delay and 86400")

def retry_delay_seconds(attempt_number:int,policy:RetryPolicy=RetryPolicy())->int|None:
    if not isinstance(policy, RetryPolicy): raise TypeError("policy must be a RetryPolicy")
    if isinstance(attempt_number,bool) or not isinstance(attempt_number,int): raise TypeError("attempt_number must be an integer")
    if attempt_number<1: raise ValueError("attempt_number must be positive")
    if attempt_number>=policy.max_attempts: return None
    return min(policy.base_delay_seconds*(2**min(attempt_number-1,30)),policy.max_delay_seconds)

def retry_delay_with_jitter(attempt_number:int,*,random_value:float,jitter_fraction:float=0.2,policy:RetryPolicy=RetryPolicy())->int|None:
    """Apply reproducible symmetric jitter; caller supplies the random sample."""
    if not isinstance(policy, RetryPolicy): raise TypeError("policy must be a RetryPolicy")
    if isinstance(random_value,bool) or not isinstance(random_value,(int,float)): raise TypeError("random_value must be a number")
    if not isfinite(random_value) or not 0<=random_value<=1: raise ValueError("random_value must be finite and between zero and one")
    if isinstance(jitter_fraction,bool) or not isinstance(jitter_fraction,(int,float)): raise TypeError("jitter_fraction must be a number")
    if not isfinite(jitter_fraction) or not 0<=jitter_fraction<=0.5: raise ValueError("jitter_fraction must be finite and between zero and 0.5")
    base=retry_delay_seconds(attempt_number,policy)
    if base is None: return None
    multiplier=1-jitter_fraction+2*jitter_fraction*random_value
    return max(1,min(policy.max_delay_seconds,round(base*multiplier)))
