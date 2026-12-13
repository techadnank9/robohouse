import random
import pytest
from hbench.stats import wilson_interval, bootstrap_median_ci, summarize


def test_wilson():
    assert wilson_interval(8, 10) == pytest.approx((0.490, 0.943), abs=.001)
    assert wilson_interval(0, 0) == (0, 1)
    assert wilson_interval(0, 10)[0] == pytest.approx(0)
    assert wilson_interval(10, 10)[1] == pytest.approx(1)
    with pytest.raises(ValueError):
        wilson_interval(11, 10)


def test_bootstrap():
    state = random.getstate()
    assert bootstrap_median_ci([]) is None
    assert bootstrap_median_ci([3]) == (3, 3)
    a = bootstrap_median_ci([1, 2, 3, 8, 9], seed=42)
    assert a == bootstrap_median_ci([1, 2, 3, 8, 9], seed=42)
    assert a[0] <= 3 <= a[1]
    assert random.getstate() == state


def test_summary_macro_average_and_successful_times():
    records = [dict(task_id='a', category='mobility', success=True, sim_time_s=t, falls=0) for t in [1, 2, 3, 4]]
    records += [dict(task_id='b', category='mobility', success=False, sim_time_s=99, falls=2, failure_reason='fall')]
    suite = {'tasks': [{'id': 'a', 'category': 'mobility', 'provisional': False}, {'id': 'b', 'category': 'mobility'}, {'id': 'c', 'category': 'manipulation'}]}
    s = summarize(records, suite)
    a, b, c = s['tasks']
    assert a['median_time_s'] == 2.5
    assert a['iqr_time_s'] == [1.75, 3.25]
    assert a['provisional'] is False
    assert b['median_time_s'] is None
    assert b['falls_mean'] == 2
    assert c['n'] == 0 and c['success_rate'] is None
    assert s['overall']['score'] == .5
    assert s['overall']['n_tasks'] == 2
    assert s['overall']['n_trials'] == 5
    assert s['categories'][0]['score'] == .5
    assert s['failures'] == {'fall': 1}
    assert summarize([])['overall']['score'] is None


def test_failure_counts_and_single_success():
    records = [dict(task_id='one', success=True, sim_time_s=7, falls=0),
               dict(task_id='one', success=False, sim_time_s=90, falls=1, failure_reason='timeout'),
               dict(task_id='one', success=False, sim_time_s=100, falls=2, failure_reason=None)]
    task = summarize(records)['tasks'][0]
    assert task['median_time_s'] == 7
    assert task['iqr_time_s'] == [7, 7]
    assert task['time_ci'] == (7, 7)
    assert task['falls_mean'] == 1
    assert task['failures'] == {'task_failed': 1, 'timeout': 1}
    with pytest.raises(ValueError):
        bootstrap_median_ci([1], iters=0)
