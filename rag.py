from haystack import Pipeline
from haystack.components.builders import PromptBuilder
from haystack.components.generators import OpenAIGenerator
from haystack.utils import Secret
from haystack_integrations.components.retrievers.pinecone import PineconeEmbeddingRetriever
from components.embedders import get_text_embedder
from components.document_store import get_document_store
from core.settings import settings

def create_rag_pipeline():
    document_store = get_document_store()
    
    template = """
    Ответь на вопрос, используя ТОЛЬКО предоставленный контекст. 
    Если ответа нет в тексте, скажи: "В моих документах нет такой информации".
    
    Контекст:
    {% for doc in documents %}
        {{ doc.content }}
    {% endfor %}
    
    Вопрос: {{ query }}
    Ответ:
    """
    
    pipeline = Pipeline()
    pipeline.add_component("text_embedder", get_text_embedder())
    pipeline.add_component("retriever", PineconeEmbeddingRetriever(document_store=document_store))
    pipeline.add_component("prompt_builder", PromptBuilder(template=template))
    pipeline.add_component("llm", OpenAIGenerator(
        api_key=Secret.from_token(settings.OPENAI_API_KEY),
        api_base_url=settings.OPENAI_BASE_URL,
        model=settings.GENERATION_MODEL
    ))
    
    pipeline.connect("text_embedder.embedding", "retriever.query_embedding")
    pipeline.connect("retriever", "prompt_builder.documents")
    pipeline.connect("prompt_builder", "llm")
    
    return pipeline