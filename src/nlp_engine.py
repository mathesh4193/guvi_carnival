import re

class NLPProcessor:
    def __init__(self):
        self.nlp = None
        # Spacy is causing DLL load errors/crashes in this environment.
        # Disabling it to prevent server crash.
        # try:
        #     import spacy
        #     try:
        #         self.nlp = spacy.load("en_core_web_sm")
        #     except Exception:
        #         # Try to download if missing, or just fail silently
        #         print("Warning: spacy model 'en_core_web_sm' not found. Using fallback regex methods.")
        # except ImportError:
        #     print("Warning: spacy library not found. Using fallback regex methods.")
        print("Spacy disabled due to environment issues. Using fallback regex methods.")

    def extract_entities(self, text):
        """
        Extracts entities using Spacy if available, otherwise simple regex for dates/emails.
        """
        entities = []
        if self.nlp:
            try:
                doc = self.nlp(text[:100000]) # Limit text length for spacy
                entities = [(ent.text, ent.label_) for ent in doc.ents]
                return entities
            except Exception as e:
                print(f"Spacy error: {e}")
        
        # Fallback Regex extraction
        # Dates
        date_pattern = r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? \d{4}\b'
        dates = re.findall(date_pattern, text)
        for date in dates:
            if isinstance(date, tuple): date = " ".join(date)
            entities.append((date, "DATE"))
            
        # Money
        money_pattern = r'[\$€£₹]\s?[\d,]+(?:\.\d{2})?'
        money = re.findall(money_pattern, text)
        for m in money:
            entities.append((m, "MONEY"))
            
        return entities

    def extract_clauses(self, text):
        """
        Splits text into clauses based on numbering or paragraph breaks.
        """
        # Heuristic: Split by lines that look like clause headers (e.g., "1. ", "1.1 ", "ARTICLE I")
        # Or just split by double newlines for paragraphs
        
        clauses = []
        paragraphs = text.split('\n\n')
        
        for p in paragraphs:
            clean_p = p.strip()
            if len(clean_p) > 20: # Filter out short headers/noise
                clauses.append(clean_p)
                
        return clauses
