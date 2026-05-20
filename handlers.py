import os
import traceback
from telegram import Update
from telegram.ext import ContextTypes
from pipelines.indexing import create_indexing_pipeline
from pipelines.rag import create_rag_pipeline
from haystack.components.generators import OpenAIGenerator
from docling_haystack.converter import DoclingConverter # Добавили импорт напрямую
from haystack.utils import Secret
from core.settings import settings

# Инициализация
indexing_pipeline = create_indexing_pipeline()
rag_pipeline = create_rag_pipeline()
doc_converter = DoclingConverter() # Создаем конвертер отдельно для резюме

summarizer = OpenAIGenerator(
    api_key=Secret.from_token(settings.OPENAI_API_KEY),
    api_base_url=settings.OPENAI_BASE_URL,
    model=settings.GENERATION_MODEL
)

async def handle_document(update: Update, context: ContextTypes.DEFAULT_TYPE):
    doc = update.message.document
    file = await doc.get_file()
    
    os.makedirs(settings.DOWNLOADS_DIR, exist_ok=True)
    file_path = settings.DOWNLOADS_DIR / doc.file_name
    await file.download_to_drive(file_path)
    
    status_msg = await update.message.reply_text("Файл получен. Выполняю индексацию и подготовку резюме... ⚙️")
    
    try:
        file_path_str = str(file_path)
        
        # 1. Запускаем индексацию в Pinecone (тихо, без возврата текста)
        indexing_pipeline.run({"converter": {"paths": [file_path_str]}})
        
        # 2. Извлекаем текст напрямую через конвертер ДЛЯ РЕЗЮМЕ
        # Это сработает на 100%, так как не зависит от настроек пайплайна
        conversion_result = doc_converter.run(paths=[file_path_str])
        docs = conversion_result.get("documents", [])
        
        if docs:
            text_content = " ".join([d.content for d in docs if d.content])[:2000]
            await status_msg.edit_text("✅ Документ проиндексирован!")

            # 3. Генерируем резюме
            prompt = f"Напиши краткое резюме этого текста одним предложением:\n\n{text_content}"
            summary_output = summarizer.run(prompt=prompt)
            
            await update.message.reply_text(
                f"📝 **Резюме:** {summary_output['replies'][0]}", 
                parse_mode="Markdown"
            )
        else:
            await status_msg.edit_text("✅ Файл сохранен, но текст для резюме не извлечен.")

    except Exception as e:
        print(f"--- ERROR ---\n{traceback.format_exc()}")
        await update.message.reply_text(f"❌ Ошибка: {str(e)}")

async def handle_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text
    if len(query) < 2: return
    try:
        result = rag_pipeline.run({
            "text_embedder": {"text": query},
            "prompt_builder": {"query": query}
        })
        await update.message.reply_text(result["llm"]["replies"][0])
    except Exception:
        await update.message.reply_text("⚠️ Ошибка при поиске ответа.")