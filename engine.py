import re
import spacy
import tiktoken
from lemminflect import getAllLemmas


class AdvancedPromptOptimizer:
    def __init__(self):
        self.nlp = spacy.load("en_core_web_sm")
        self.tokenizer = tiktoken.get_encoding("cl100k_base")

    def optimize(self, prompt: str, aggressiveness: float = 0.7) -> tuple:
        """Optimize prompt with token counting"""
        optimized = self._apply_rules(prompt, aggressiveness)
        optimized = self._linguistic_optimize(optimized, aggressiveness)
        optimized = re.sub(r"\s+", " ", optimized).strip()

        try:
            orig_tokens = len(self.tokenizer.encode(prompt))
            new_tokens = len(self.tokenizer.encode(optimized))

        except:
            orig_tokens = len(prompt.split())
            new_tokens = len(optimized.split())

        return optimized, orig_tokens, new_tokens

    def _apply_rules(self, text: str, aggressiveness: float) -> str:
        rules = [
            # Remove politeness and intensifiers
            (r"\b(please\s+)?(kindly\s+)?(carefully|very|extremely|really|quite)\b", "", 0.8),
            # Shorten common phrases
            (r"\b(advantages and disadvantages)\b", "pros/cons", 0.9),
            (r"\b(for example|e\.g\.|such as|i\.e\.)\b", "e.g.", 0.9),
            # Format specifications
            (r"\b(output|provide|give|return)\s+in\s+(JSON|json)\s+format\b", "JSON:", 1.0),
            (r"\b(in\s+)?(a\s+)?detailed\s+(way|manner|format)\b", "", 0.8),
            # Common fillers
            (r"\b(I\s+want\s+to|I\s+need\s+(to|a)|I\s+would\s+like\s+(to|a))\b", "", 0.7),
            (r"\b(can\s+you|could\s+you|would\s+you)\b", "", 0.8),
            # Duplicate words
            (r"\b(\w+)\s+\1\b", r"\1", 0.0),  # Always remove duplicates
            # Multiple spaces
            (r"\s{2,}", " ", 0.0),  # Always apply
        ]
        for pattern, repl, priority in rules:
            if priority >= aggressiveness:
                text = re.sub(pattern, repl, text, flags=re.IGNORECASE)
        return text

    def _linguistic_optimize(self, text: str, aggressiveness: float) -> str:
        if not text.strip():
            return text
        doc = self.nlp(text)
        optimized = []

        for token in doc:
            # Skip punctuation and spaces
            if token.pos_ in ("PUNCT", "SPACE"):
                continue

            # Always keep core content words
            if token.pos_ in ("NOUN", "PROPN", "NUM", "ADJ"):
                optimized.append(token.text)
            elif token.pos_ == "VERB":
                # Convert to base form for high aggressiveness
                if aggressiveness >= 0.8:
                    base_form = token.lemma_
                    optimized.append(base_form)
                else:
                    optimized.append(token.text)
            elif token.pos_ in ("ADV", "DET", "PRON"):
                # Remove adverbs, determiners, pronouns at higher aggressiveness
                if aggressiveness < 0.6:
                    optimized.append(token.text)
            else:
                # Keep other parts of speech
                optimized.append(token.text)

        return " ".join(optimized)
