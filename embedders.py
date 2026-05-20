from haystack.components.embedders import OpenAIDocumentEmbedder, OpenAITextEmbedder
from haystack.utils import Secret
from core.settings import settings

def get_document_embedder():
    return OpenAIDocumentEmbedder(
        api_key=Secret.from_token(settings.OPENAI_API_KEY),
        api_base_url=settings.OPENAI_BASE_URL,
        model=settings.EMBEDDING_MODEL
    )

def get_text_embedder():
    return OpenAITextEmbedder(
        api_key=Secret.from_token(settings.OPENAI_API_KEY),
        api_base_url=settings.OPENAI_BASE_URL,
        model=settings.EMBEDDING_MODEL
    )