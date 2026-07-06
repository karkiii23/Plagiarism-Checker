"""
Advanced NLP Preprocessing Module

Steps:
1. Lowercase
2. Remove HTML tags
3. Remove URLs
4. Remove Email IDs
5. Remove Numbers
6. Remove Punctuation
7. Remove Extra Whitespaces
8. Tokenization
9. Stopword Removal
10. Lemmatization
11. Sentence Segmentation
"""

import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.tokenize import sent_tokenize
from nltk.stem import WordNetLemmatizer

# Download (only first time)
nltk.download("punkt", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

stop_words = set(stopwords.words("english"))

lemmatizer = WordNetLemmatizer()


class TextPreprocessor:

    def __init__(self):
        pass

    ##############################################
    # Lowercase
    ##############################################

    def lowercase(self, text):

        return text.lower()

    ##############################################
    # Remove HTML
    ##############################################

    def remove_html(self, text):

        return re.sub(r"<.*?>", " ", text)

    ##############################################
    # Remove URL
    ##############################################

    def remove_urls(self, text):

        return re.sub(r"http\S+|www\S+", " ", text)

    ##############################################
    # Remove Email
    ##############################################

    def remove_emails(self, text):

        return re.sub(r"\S+@\S+", " ", text)

    ##############################################
    # Remove Numbers
    ##############################################

    def remove_numbers(self, text):

        return re.sub(r"\d+", " ", text)

    ##############################################
    # Remove Punctuation
    ##############################################

    def remove_punctuation(self, text):

        return re.sub(r"[^\w\s]", " ", text)

    ##############################################
    # Normalize Spaces
    ##############################################

    def normalize_spaces(self, text):

        return re.sub(r"\s+", " ", text).strip()

    ##############################################
    # Tokenization
    ##############################################

    def tokenize(self, text):

        return word_tokenize(text)

    ##############################################
    # Stopword Removal
    ##############################################

    def remove_stopwords(self, tokens):

        return [

            word

            for word in tokens

            if word not in stop_words

        ]

    ##############################################
    # Lemmatization
    ##############################################

    def lemmatize(self, tokens):

        return [

            lemmatizer.lemmatize(word)

            for word in tokens

        ]

    ##############################################
    # Sentence Segmentation
    ##############################################

    def sentence_segmentation(self, text):

        return sent_tokenize(text)

    ##############################################
    # Complete Pipeline
    ##############################################

    def preprocess(self, text):

        text = self.lowercase(text)

        text = self.remove_html(text)

        text = self.remove_urls(text)

        text = self.remove_emails(text)

        text = self.remove_numbers(text)

        text = self.remove_punctuation(text)

        text = self.normalize_spaces(text)

        tokens = self.tokenize(text)

        tokens = self.remove_stopwords(tokens)

        tokens = self.lemmatize(tokens)

        clean_text = " ".join(tokens)

        sentences = self.sentence_segmentation(clean_text)

        return {

            "clean_text": clean_text,

            "tokens": tokens,

            "sentences": sentences

        }