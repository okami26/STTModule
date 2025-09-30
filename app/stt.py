import io
import tempfile

import whisper
from loguru import logger
import soundfile as sf

class STTGenerator:
    def __init__(self, model_name):
        self.stt = whisper.load_model(model_name)

    def generate_stt(self, upload_file):
        try:

            with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
                tmp.write(upload_file.file.read())
                tmp_path = tmp.name

            text = self.stt.transcribe(tmp_path)

            logger.info(f"Текст голосового сообщения готов: {text}")
            return text["text"]

        except Exception as e:

            logger.error(f"Произошла ошибка при получении текста голосового сообщения: {e}")
            return None

stt_generator = STTGenerator(model_name="base")