import tempfile
from typing import BinaryIO
from starlette.concurrency import run_in_threadpool
import os
import shutil
import fitz  # PyMuPDF
import docx  # python-docx
from fastapi import UploadFile
from src.core.exceptions import AppError
from loguru import logger

class DocumentParserService:
    @staticmethod
    async def parse(file: UploadFile) -> str:
        filename = file.filename or ""
        try:
            return await run_in_threadpool(DocumentParserService._parse_file, file.file, filename)
        finally:
            await file.seek(0)

    @staticmethod
    def _parse_file(source: BinaryIO, filename: str) -> str:
        """Extract text in a worker thread and remove the temporary copy."""
        ext = os.path.splitext(filename)[1].lower().lstrip(".")
        if ext not in {"txt", "pdf", "docx"}:
            raise AppError("Поддерживаются только файлы PDF, DOCX и TXT.", status_code=400)

        # Создаем временный файл
        fd, temp_path = tempfile.mkstemp(suffix=f".{ext}")
        
        try:
            # Стримим загружаемый файл прямо на диск
            with os.fdopen(fd, 'wb') as tmp:
                shutil.copyfileobj(source, tmp)

            # Парсим в зависимости от формата, читая уже с диска
            if ext == 'txt':
                with open(temp_path, 'r', encoding='utf-8') as f:
                    return f.read().strip()
                    
            elif ext == 'pdf':
                text = ""
                with fitz.open(temp_path) as doc:
                    for page in doc:
                        text += page.get_text() + "\n"
                return text.strip()
                
            elif ext == 'docx':
                doc = docx.Document(temp_path)
                return "\n".join([para.text for para in doc.paragraphs]).strip()
                
        except Exception as e:
            logger.error(f"Ошибка при извлечении текста из {filename}: {str(e)}")
            raise AppError("Failed to parse document content", status_code=500)
        finally:
            # Всегда закрываем и удаляем временный файл, освобождая диск
            if os.path.exists(temp_path):
                os.remove(temp_path)

document_parser = DocumentParserService()
