import pytest
from dainik_sahayak_api.sync_retry import RetryPolicy,retry_delay_seconds,retry_delay_with_jitter

def test_retry_delay_exponential_and_capped():
    p=RetryPolicy(max_attempts=8,base_delay_seconds=2,max_delay_seconds=10)
    assert [retry_delay_seconds(i,p) for i in range(1,8)]==[2,4,8,10,10,10,10]

def test_retry_exhaustion():
    assert retry_delay_seconds(3,RetryPolicy(max_attempts=3)) is None

@pytest.mark.parametrize("attempt",[0,-1,True,1.5,"2"])
def test_invalid_attempt_rejected(attempt):
    with pytest.raises((TypeError,ValueError)): retry_delay_seconds(attempt)

def test_jitter_is_deterministic_and_bounded():
    p=RetryPolicy(max_attempts=5,base_delay_seconds=10,max_delay_seconds=30)
    assert retry_delay_with_jitter(1,random_value=0,policy=p)==8
    assert retry_delay_with_jitter(1,random_value=1,policy=p)==12
    assert retry_delay_with_jitter(1,random_value=.5,policy=p)==10

def test_jitter_respects_cap_and_exhaustion():
    p=RetryPolicy(max_attempts=3,base_delay_seconds=10,max_delay_seconds=15)
    assert retry_delay_with_jitter(2,random_value=1,policy=p)==15
    assert retry_delay_with_jitter(3,random_value=.5,policy=p) is None

@pytest.mark.parametrize("kwargs",[{"random_value":-1},{"random_value":2},{"jitter_fraction":-.1},{"jitter_fraction":.6}])
def test_invalid_jitter_rejected(kwargs):
    with pytest.raises((TypeError,ValueError)): retry_delay_with_jitter(1,random_value=.5,**kwargs)

@pytest.mark.parametrize("kwargs", [
    {"max_attempts": 0}, {"max_attempts": 21}, {"base_delay_seconds": 0},
    {"base_delay_seconds": 3601}, {"max_delay_seconds": 1},
    {"max_delay_seconds": 86401}, {"max_attempts": True},
])
def test_invalid_retry_policy_is_rejected(kwargs):
    with pytest.raises((TypeError, ValueError)):
        RetryPolicy(**kwargs)


@pytest.mark.parametrize("kwargs", [
    {"random_value": float("nan")}, {"random_value": float("inf")},
    {"random_value": float("-inf")}, {"jitter_fraction": float("nan")},
    {"jitter_fraction": float("inf")},
])
def test_non_finite_jitter_inputs_are_rejected(kwargs):
    with pytest.raises(ValueError):
        retry_delay_with_jitter(1, random_value=kwargs.pop("random_value", 0.5), **kwargs)


@pytest.mark.parametrize("policy", [None, {}, "default", True])
def test_retry_scheduler_rejects_non_policy_objects(policy):
    with pytest.raises(TypeError, match="RetryPolicy"):
        retry_delay_seconds(1, policy)


def test_jitter_rejects_invalid_policy_before_other_arguments():
    with pytest.raises(TypeError, match="RetryPolicy"):
        retry_delay_with_jitter(1, random_value=float("nan"), policy={})


def test_jitter_rejects_boolean_random_sample():
    with pytest.raises((TypeError, ValueError)):
        retry_delay_with_jitter(1, random_value=True)
