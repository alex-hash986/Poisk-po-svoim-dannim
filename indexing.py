from haystack import Pipeline
from haystack.components.writers import DocumentWriter
from haystack_integrations.document_stores.pinecone import PineconeDocumentStore
from docling_haystack.converter import DoclingConverter
from haystack.utils import Secret  # Добавляем импорт Secret
from core.settings import settings
from components.embedders import get_document_embedder

def create_indexing_pipeline():
    # Оборачиваем API-ключ в Secret.from_token, чтобы избежать ошибки resolve_value
    document_store = PineconeDocumentStore(
        api_key=Secret.from_token(settings.PINECONE_API_KEY),
        index=settings.PINECONE_INDEX_NAME,
        dimension=1536
    )
    
    pipeline = Pipeline()
    
    pipeline.add_component("converter", DoclingConverter())
    pipeline.add_component("embedder", get_document_embedder())
    pipeline.add_component("writer", DocumentWriter(document_store=document_store))
    
    pipeline.connect("converter", "embedder")
    pipeline.connect("embedder", "writer")
    
    return pipeline