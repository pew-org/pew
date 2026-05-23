import os

import pew
from pew import pew as pew_module

import pytest

@pytest.mark.skipif(os.environ.get('NIX'), reason='Needed only outside of Nix')
def test_current_pew():
    "Sometimes the tox test runner won't pick up the correct/current project"
    assert not pew.__file__.startswith('/nix')


def test_version_cmd_prints_distribution_version(monkeypatch, capsys):
    monkeypatch.setattr(
        pew_module, 'package_version', lambda name: '1.2.0'
    )

    pew_module.version_cmd([])

    assert capsys.readouterr().out == '1.2.0\n'


def test_version_cmd_handles_missing_distribution(monkeypatch, capsys):
    monkeypatch.setattr(
        pew_module, 'package_version', lambda name: None
    )

    pew_module.version_cmd([])

    captured = capsys.readouterr()
    assert captured.out == 'unknown\n'
    assert 'failed to get our own package' in captured.err
