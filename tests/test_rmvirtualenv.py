from subprocess import check_call

import pytest

from pew._utils import invoke_pew as invoke


@pytest.fixture()
def to_be_deleted(workon_home):
    envname = 'to_be_deleted'
    invoke('new', envname, '-d')
    yield envname
    assert not (workon_home / envname).exists()


def test_remove(to_be_deleted):
    invoke('rm', to_be_deleted)


def test_no_such_env(workon_home):
    assert not (workon_home / 'not_here').exists()
    assert invoke('rm', 'not_here').returncode != 0


def test_rm_empty_name_refuses_workon_home(workon_home):
    """pew rm "" must not delete WORKON_HOME (pathlib empty join)."""
    invoke('new', 'keep_me', '-d')
    assert (workon_home / 'keep_me').exists()
    result = invoke('rm', '')
    assert result.returncode != 0
    assert workon_home.exists()
    assert (workon_home / 'keep_me').exists()
    invoke('rm', 'keep_me')
