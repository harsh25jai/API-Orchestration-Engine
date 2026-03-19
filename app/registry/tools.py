from app.services.api_service import api_service

# Tools Mapping
TOOLS = {
    "get_post_by_id": api_service.get_post_by_id,
    "get_user_by_id": api_service.get_user_by_id
}

# Metadata for AI Planner
TOOL_METADATA = [
    {
        "name": "get_post_by_id",
        "description": "Fetches a post's content and its author's ID by post ID.",
        "params": {"post_id": "int"}
    },
    {
        "name": "get_user_by_id",
        "description": "Fetches a user's profile information by user ID.",
        "params": {"user_id": "int"}
    }
]
