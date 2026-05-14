class ImagePreprocessor:
    """
    Cleans, deskews, or normalizes an image before OCR extraction.
    """
    def preprocess_image(self, file_content: bytes) -> bytes:
        """
        In a production pipeline, OpenCV would be used here: 
        e.g., cv2.threshold(), cv2.fastNlMeansDenoising()
        
        For this take-home, we pass the raw bytes directly to OpenAI Vision 
        since it natively handles extreme noise well.
        """
        return file_content

    def clean_text_artifacts(self, text: str) -> str:
        """
        Preprocessing on raw extracted text to fix massive artifacts before chunking.
        """
        return text.strip().replace("\r", "")

preprocessor = ImagePreprocessor()
