import re
import spacy

# Load the spaCy model once
nlp = spacy.load("en_core_web_sm")

def clean_and_tokenize(text: str):
    """
    Cleans text by:
    - Lowercasing
    - Removing punctuation (!, ., etc.)
    - Removing stopwords
    - Removing extra spaces
    - Returning list of meaningful tokens
    """

    # Convert to lowercase
    text = text.lower()

    # Remove exclamation marks, full stops, and other punctuation
    text = re.sub(r'[!.,?;:]', '', text)

    # Process text using spaCy
    doc = nlp(text)

    # Remove stopwords and spaces
    filtered_tokens = [token.text.strip() for token in doc if not token.is_stop and token.text.strip()]

    return filtered_tokens
