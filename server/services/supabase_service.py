import logging
from typing import Dict, Any, Optional, List, TYPE_CHECKING, Any as TypingAny

from config.settings import settings

SUPABASE_IMPORT_ERROR: Optional[Exception] = None

try:
    from supabase import create_client, Client
except Exception as exc:  # pragma: no cover - runtime compatibility guard
    create_client = None  # type: ignore[assignment]
    Client = TypingAny  # type: ignore[assignment]
    SUPABASE_IMPORT_ERROR = exc

logger = logging.getLogger(__name__)


class SupabaseService:
    """
    Service class to handle interactions with Supabase for authentication,
    database operations, and storage.
    """

    def __init__(self):
        self.supabase_url = settings.supabase_url
        self.supabase_key = settings.supabase_key
        self.client: Optional[Client] = None

        if SUPABASE_IMPORT_ERROR:
            logger.error(
                "Supabase SDK could not be imported. Falling back to no-op client. Error: %s",
                SUPABASE_IMPORT_ERROR,
            )
            return

        if self.supabase_url and self.supabase_key and create_client:
            try:
                self.client = create_client(self.supabase_url, self.supabase_key)
                logger.info("Supabase client initialized successfully")
            except Exception as e:
                logger.error(f"Failed to initialize Supabase client: {str(e)}")
                self.client = None
        else:
            logger.warning("Supabase URL or Key not set in environment variables, or Supabase SDK unavailable")

    async def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Retrieve user information by ID.

        Args:
            user_id: The ID of the user to retrieve

        Returns:
            User information or None if not found
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return None

        try:
            response = self.client.table("users").select("*").eq("id", user_id).execute()
            users = response.data

            if users:
                return users[0]
            else:
                logger.info(f"User with ID {user_id} not found")
                return None

        except Exception as e:
            logger.error(f"Error retrieving user by ID: {str(e)}")
            return None

    async def create_user_session(self, user_id: str, session_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Create a new user session in the database.

        Args:
            user_id: The ID of the user
            session_data: Additional session data

        Returns:
            Created session information or None if failed
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return None

        try:
            session_record = {
                "user_id": user_id,
                "session_data": session_data,
                "created_at": "now()",
                "updated_at": "now()"
            }

            response = self.client.table("user_sessions").insert(session_record).execute()
            sessions = response.data

            if sessions:
                return sessions[0]
            else:
                logger.error("Failed to create user session")
                return None

        except Exception as e:
            logger.error(f"Error creating user session: {str(e)}")
            return None

    async def get_user_sessions(self, user_id: str) -> List[Dict[str, Any]]:
        """
        Retrieve all sessions for a user.

        Args:
            user_id: The ID of the user

        Returns:
            List of user sessions
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return []

        try:
            response = self.client.table("user_sessions").select("*").eq("user_id", user_id).execute()
            return response.data

        except Exception as e:
            logger.error(f"Error retrieving user sessions: {str(e)}")
            return []

    async def save_chat_interaction(self, user_id: Optional[str], session_id: str,
                                  message: str, response: str, intent: str) -> bool:
        """
        Save a chat interaction to the database.

        Args:
            user_id: The ID of the user (optional)
            session_id: The session ID
            message: The user's message
            response: The system's response
            intent: The classified intent

        Returns:
            True if saved successfully, False otherwise
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return False

        try:
            interaction_record = {
                "user_id": user_id,
                "session_id": session_id,
                "user_message": message,
                "ai_response": response,
                "intent": intent,
                "timestamp": "now()"
            }

            response = self.client.table("chat_interactions").insert(interaction_record).execute()

            if response.data:
                logger.info(f"Chat interaction saved for session {session_id}")
                return True
            else:
                logger.error("Failed to save chat interaction")
                return False

        except Exception as e:
            logger.error(f"Error saving chat interaction: {str(e)}")
            return False

    async def get_user_interactions(self, user_id: str, limit: int = 50) -> List[Dict[str, Any]]:
        """
        Retrieve chat interactions for a user.

        Args:
            user_id: The ID of the user
            limit: Maximum number of interactions to retrieve

        Returns:
            List of chat interactions
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return []

        try:
            response = (self.client.table("chat_interactions")
                       .select("*")
                       .eq("user_id", user_id)
                       .order("timestamp", desc=True)
                       .limit(limit)
                       .execute())
            return response.data

        except Exception as e:
            logger.error(f"Error retrieving user interactions: {str(e)}")
            return []

    async def authenticate_user(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        """
        Authenticate a user with email and password.

        Args:
            email: User's email
            password: User's password

        Returns:
            User information if authentication successful, None otherwise
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return None

        try:
            # This is a simplified authentication - in a real implementation,
            # you would use Supabase's auth methods
            response = (self.client.table("users")
                       .select("*")
                       .eq("email", email)
                       .execute())
            users = response.data

            if users:
                user = users[0]
                # In a real implementation, you would verify the password hash
                # For now, we'll just return the user if found
                return user
            else:
                logger.info(f"Authentication failed: User with email {email} not found")
                return None

        except Exception as e:
            logger.error(f"Error during authentication: {str(e)}")
            return None

    async def get_user_profile(self, user_id: str) -> Optional[Dict[str, Any]]:
        """
        Get user profile information.

        Args:
            user_id: The ID of the user

        Returns:
            User profile information or None if not found
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return None

        try:
            response = self.client.table("user_profiles").select("*").eq("user_id", user_id).execute()
            profiles = response.data

            if profiles:
                return profiles[0]
            else:
                logger.info(f"User profile for ID {user_id} not found")
                return None

        except Exception as e:
            logger.error(f"Error retrieving user profile: {str(e)}")
            return None

    async def update_user_profile(self, user_id: str, profile_data: Dict[str, Any]) -> bool:
        """
        Update user profile information.

        Args:
            user_id: The ID of the user
            profile_data: Profile data to update

        Returns:
            True if updated successfully, False otherwise
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return False

        try:
            response = (self.client.table("user_profiles")
                       .update(profile_data)
                       .eq("user_id", user_id)
                       .execute())

            if response.data:
                logger.info(f"User profile updated for user ID {user_id}")
                return True
            else:
                logger.error(f"Failed to update user profile for user ID {user_id}")
                return False

        except Exception as e:
            logger.error(f"Error updating user profile: {str(e)}")
            return False

    async def get_course_enrollments(self, user_id: str) -> List[Dict[str, Any]]:
        """
        Get course enrollments for a user.

        Args:
            user_id: The ID of the user

        Returns:
            List of course enrollments
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return []

        try:
            response = (self.client.table("course_enrollments")
                       .select("courses(*)")
                       .eq("user_id", user_id)
                       .execute())
            return response.data

        except Exception as e:
            logger.error(f"Error retrieving course enrollments: {str(e)}")
            return []

    async def check_certification_status(self, user_id: str, course_id: str) -> Optional[Dict[str, Any]]:
        """
        Check certification status for a user in a specific course.

        Args:
            user_id: The ID of the user
            course_id: The ID of the course

        Returns:
            Certification status information or None
        """
        if not self.client:
            logger.error("Supabase client not initialized")
            return None

        try:
            response = (self.client.table("certifications")
                       .select("*")
                       .eq("user_id", user_id)
                       .eq("course_id", course_id)
                       .execute())
            certifications = response.data

            if certifications:
                return certifications[0]
            else:
                logger.info(f"No certification found for user {user_id} in course {course_id}")
                return None

        except Exception as e:
            logger.error(f"Error checking certification status: {str(e)}")
            return None


# Example usage
async def test_supabase_service():
    """
    Test function for the Supabase Service.
    """
    service = SupabaseService()

    if service.client:
        print("Supabase service initialized successfully")
        # Test operations would go here
    else:
        print("Supabase service not initialized - check environment variables")


if __name__ == "__main__":
    import asyncio
    asyncio.run(test_supabase_service())