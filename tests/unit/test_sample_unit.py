"""
Sample unit tests to demonstrate unit test structure and fixtures.
"""
import pytest


@pytest.mark.unit
class TestSampleUnit:
    """Sample unit test class."""
    
    def test_basic_assertion(self):
        """Basic unit test example."""
        assert 1 + 1 == 2
    
    def test_string_operations(self):
        """Test string operations."""
        test_string = "Hello, World!"
        assert test_string.upper() == "HELLO, WORLD!"
        assert test_string.lower() == "hello, world!"
        assert len(test_string) == 13
    
    def test_list_operations(self):
        """Test list operations."""
        test_list = [1, 2, 3, 4, 5]
        assert len(test_list) == 5
        assert sum(test_list) == 15
        assert max(test_list) == 5
        assert min(test_list) == 1
    
    def test_with_mock_config(self, mock_config):
        """Test using mock config fixture."""
        assert mock_config.TESTING
        assert mock_config.SECRET_KEY is not None
    
    def test_with_sample_data(self, sample_user_data):
        """Test using sample data fixture."""
        assert sample_user_data['username'] == 'testuser'
        assert '@' in sample_user_data['email']
        assert len(sample_user_data['password']) >= 8