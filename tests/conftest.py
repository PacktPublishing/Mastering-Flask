"""
Shared pytest fixtures for the Flask testing infrastructure.
"""
import os
import tempfile
import pytest
from unittest.mock import MagicMock


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield temp_dir


@pytest.fixture
def temp_file():
    """Create a temporary file for testing."""
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        yield temp_file.name
    try:
        os.unlink(temp_file.name)
    except OSError:
        pass


@pytest.fixture
def mock_config():
    """Provide a mock configuration object for testing."""
    config = MagicMock()
    config.TESTING = True
    config.SECRET_KEY = 'test-secret-key'
    config.SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    config.SQLALCHEMY_TRACK_MODIFICATIONS = False
    config.WTF_CSRF_ENABLED = False
    config.CACHE_TYPE = 'simple'
    return config


@pytest.fixture
def mock_request():
    """Provide a mock request object for testing."""
    request = MagicMock()
    request.method = 'GET'
    request.args = {}
    request.form = {}
    request.json = {}
    request.headers = {}
    return request


@pytest.fixture
def mock_session():
    """Provide a mock session object for testing."""
    session = MagicMock()
    session.query.return_value = session
    session.filter.return_value = session
    session.filter_by.return_value = session
    session.first.return_value = None
    session.all.return_value = []
    return session


@pytest.fixture
def sample_user_data():
    """Provide sample user data for testing."""
    return {
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'testpassword123'
    }


@pytest.fixture
def sample_post_data():
    """Provide sample post data for testing."""
    return {
        'title': 'Test Post Title',
        'text': 'This is a test post content.',
        'date': '2023-01-01'
    }


@pytest.fixture
def sample_tag_data():
    """Provide sample tag data for testing."""
    return {
        'title': 'test-tag',
        'posts': []
    }


@pytest.fixture(scope='session', autouse=True)
def setup_test_environment():
    """Set up test environment variables."""
    os.environ['TESTING'] = 'True'
    os.environ['FLASK_ENV'] = 'testing'
    yield
    # Cleanup
    if 'TESTING' in os.environ:
        del os.environ['TESTING']
    if 'FLASK_ENV' in os.environ:
        del os.environ['FLASK_ENV']


@pytest.fixture
def mock_celery_task():
    """Provide a mock Celery task for testing."""
    task = MagicMock()
    task.delay.return_value = MagicMock(id='test-task-id', status='PENDING')
    task.apply_async.return_value = MagicMock(id='test-task-id', status='PENDING')
    return task


@pytest.fixture
def mock_mail():
    """Provide a mock mail object for testing email functionality."""
    mail = MagicMock()
    mail.send.return_value = True
    return mail