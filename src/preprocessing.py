import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


class TextPreprocessor:

    def __init__(self):
        """
        Initialize NLP preprocessing tools.
        """

        # Download required NLTK resources
        nltk.download("stopwords", quiet=True)
        nltk.download("wordnet", quiet=True)

        self.stop_words = set(
            stopwords.words("english")
        )

        self.lemmatizer = WordNetLemmatizer()

    def clean_text(self, text):
        """
        Clean and preprocess text.
        """

        # Handle empty / missing values
        if text is None:
            return ""

        if not isinstance(text, str):
            text = str(text)

        # Lowercase
        text = text.lower()

        # Remove numbers and special characters
        text = re.sub(
            r"[^a-zA-Z\s]",
            " ",
            text
        )

        # Remove extra spaces
        text = re.sub(
            r"\s+",
            " ",
            text
        ).strip()

        # Split into words
        words = text.split()

        # Remove stopwords and very short words
        words = [
            word
            for word in words
            if word not in self.stop_words
            and len(word) > 2
        ]

        # Lemmatization
        words = [
            self.lemmatizer.lemmatize(word)
            for word in words
        ]

        return " ".join(words)