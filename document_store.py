from haystack_integrations.document_stores.pinecone import PineconeDocumentStore
from haystack.utils import Secret
from core.settings import settings

def get_document_store():
    return PineconeDocumentStore(
        api_key=Secret.from_token(settings.PINECONE_API_KEY),
        index=settings.PINECONE_INDEX_NAME,
        namespace="default",
        dimension=1536
    )