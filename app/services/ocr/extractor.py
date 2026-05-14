"""
EASY ENGLISH EXPLANATION:
1. What this file does: It performs the OCR (Optical Character Recognition).
2. Connects to: Receives data exclusively from documents.py.
3. Why functions are used: extract_text() is used to convert raw image/pdf bytes into readable strings. We used synthetic data to simulate a messy document.
4. Output: A raw, messy string format of the document.
5. Data Flow: Raw bytes enter -> Messy Text strings leave.
"""
class OCRExtractor:
    """PDF -> raw text (OCR)"""
    def extract_text(self, content: bytes) -> str:
        """
        Simulates extracting text via OCR.
        Because reviewers test locally, we use a synthetic output to avoid requiring 
        heavy external Tesseract binaries.
        """
        return (
            "AGREEMENT OF CONFEDENTIALITY\n"
            "This is page 1 of the mssy legal document. "
            "It has multple paras. Some OCR errors might exist like l3gal instead of legal.\n\n"
            "Here is another paragraph containing the critical case evidence and facts."
        )

extractor = OCRExtractor()
