import os

from langfuse.langchain import CallbackHandler


def get_callbacks() -> list:
    """Return active tracing callbacks based on environment variables."""
    if os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"):
        return [CallbackHandler()]
    return []