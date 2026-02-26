import pytest
from main import parse_cron_expression
from cli import parse_args, create_backup_job, get_target, multiple_targets

@pytest.fixture
def mock_cron_expression():
    return "0 * 15 * * ??"

def test_parse_cron_expression(mock_cron_expression):
    parsed = parse_cron_expression(mock_cron_expression)
    assert isinstance(parsed, dict)

def test_create_backup_job(tmp_path, mock_cron_expression):
    mock_args = parse_args(['--cron', 'mock_cron_expression'])
    backup_job = create_backup_job(mock_args, tmp_path)
    assert backup_job is not None

def test_multiple_targets(tmp_path, mock_cron_expression):
    targets = [{'type': 'local', 'path': '/tmp'}, {'type': 'cloud', 'url': 'http://example.com'}]
    mock_args = parse_args(['--cron', 'mock_cron_expression'])
    job = create_backup_job(mock_args, tmp_path, multiple_targets=targets)
    assert len(job.targets) == 2

def test_error_handling(tmp_path):
    with pytest.raises(ValueError):
        parse_cron_expression("invalid crontab")