class Session:
    def __init__(self):
        self.user = None  # Initialize session with no user

    def clear(self):
        """Clear the session data."""
        self.user = None

# Create a global session object
session = Session()

def create_session(session_data):
    """Create a session with the provided data."""
    session.user = session_data

def clear_session():
    """Clear the current session data."""
    session.clear()

def read_session():
    """Read and return the current session data."""
    return session.user
