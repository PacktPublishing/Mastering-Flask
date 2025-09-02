"""
Sample integration tests to demonstrate integration test structure and fixtures.
"""
import pytest
import os


@pytest.mark.integration
class TestSampleIntegration:
    """Sample integration test class."""
    
    def test_file_system_interaction(self, temp_dir):
        """Test file system interactions."""
        test_file_path = os.path.join(temp_dir, "integration_test.txt")
        
        # Write to file
        with open(test_file_path, "w") as f:
            f.write("Integration test content")
        
        # Read from file
        with open(test_file_path, "r") as f:
            content = f.read()
        
        assert content == "Integration test content"
        assert os.path.exists(test_file_path)
    
    def test_multiple_fixtures(self, temp_dir, sample_user_data, sample_post_data):
        """Test using multiple fixtures together."""
        # Create a user data file
        user_file = os.path.join(temp_dir, "user.txt")
        with open(user_file, "w") as f:
            f.write(f"User: {sample_user_data['username']}")
        
        # Create a post data file
        post_file = os.path.join(temp_dir, "post.txt")
        with open(post_file, "w") as f:
            f.write(f"Post: {sample_post_data['title']}")
        
        # Verify both files exist
        assert os.path.exists(user_file)
        assert os.path.exists(post_file)
        
        # Verify contents
        with open(user_file, "r") as f:
            assert "testuser" in f.read()
        
        with open(post_file, "r") as f:
            assert "Test Post Title" in f.read()
    
    def test_environment_integration(self):
        """Test environment variable integration."""
        assert os.environ.get('TESTING') == 'True'
        assert os.environ.get('FLASK_ENV') == 'testing'