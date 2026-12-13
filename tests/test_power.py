import math

import pytest

from hbench.power import fisher_exact_p, trials_needed, trials_to_distinguish


def test_wilson_sample_sizes():
    assert trials_needed(.5, .1) == 93
    assert trials_needed(.5, .05) == 381
    assert trials_needed(.9, .1) == trials_needed(.1, .1)
    assert trials_needed(0, .5) == 1


def test_two_proportion_sample_sizes():
    assert trials_to_distinguish(.6, .8) == 82
    assert trials_to_distinguish(.7, .8) == 294
    assert trials_to_distinguish(.8, .6) == 82
    assert math.isinf(trials_to_distinguish(.7, .7))


def test_fisher_known_values():
    assert fisher_exact_p(8, 10, 2, 10) == pytest.approx(.0230141375652)
    assert fisher_exact_p(2, 10, 8, 10) == pytest.approx(.0230141375652)
    assert fisher_exact_p(0, 10, 0, 10) == 1
    assert fisher_exact_p(0, 0, 0, 0) == 1
    assert fisher_exact_p(10, 10, 10, 10) == 1


@pytest.mark.parametrize('args', [(-.1, .1), (.5, 0), (.5, float('nan'))])
def test_bad_precision(args):
    with pytest.raises(ValueError):
        trials_needed(*args)


def test_bad_comparison_inputs():
    with pytest.raises(ValueError):
        trials_to_distinguish(.5, 2)
    with pytest.raises(ValueError):
        fisher_exact_p(11, 10, 2, 10)
    with pytest.raises(ValueError):
        fisher_exact_p(1.5, 10, 2, 10)


def test_cli(capsys, tmp_path):
    import json
    from hbench.cli import main
    assert main(['power', '--p', '.6', '--half-width', '.1']) == 0
    assert 'n trials' in capsys.readouterr().out
    assert main(['power', '--p1', '.71', '--p2', '.58']) == 0
    assert 'n per arm' in capsys.readouterr().out
    for name, successes in [('a', 8), ('b', 2)]:
        root = tmp_path / name
        root.mkdir()
        (root / 'trials.jsonl').write_text('\n'.join(json.dumps({'task_id': 'walk', 'success': i < successes}) for i in range(10)))
    assert main(['power', '--runs', str(tmp_path/'a'), str(tmp_path/'b')]) == 0
    output = capsys.readouterr().out
    assert 'walk' in output and '0.023014' in output
    with pytest.raises(SystemExit):
        main(['power', '--p', '.6'])


def test_mcnemar_exact():
    from hbench.power import mcnemar_exact_p
    assert mcnemar_exact_p(0, 0) == 1.0
    assert abs(mcnemar_exact_p(7, 0) - 0.015625) < 1e-9   # 2 * 0.5**7
    assert mcnemar_exact_p(3, 3) == 1.0
