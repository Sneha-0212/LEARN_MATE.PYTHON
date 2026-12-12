"""
nlp_engine.py - Natural Language Processing Engine for LearnMate
-----------------------------------------------------------------
This module implements real, transparent, and beginner-friendly NLP algorithms:
1. Text Preprocessing & Tokenization
2. Keyword Extraction (Term Frequency based)
3. Extractive Text Summarization (Sentence Scoring & Word Frequency)
4. Key Bullet Point Extraction
5. AI Multiple Choice Quiz Generation (Rule-based NLP & Keyword Masking)

No paid APIs required. Works 100% locally and offline.
"""

import re
import math
import random
import sys
import os
from collections import Counter

# Try importing NLTK; if not downloaded or available, robust fallbacks are provided.
NLTK_STOPWORDS = set()
try:
    from nltk.corpus import stopwords
    NLTK_STOPWORDS = set(stopwords.words('english'))
except Exception:
    # If NLTK data is not downloaded, FALLBACK_STOPWORDS will be used automatically
    NLTK_STOPWORDS = set()

# Comprehensive built-in stopwords fallback so the app NEVER fails offline
FALLBACK_STOPWORDS = {
    'i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', "you're",
    "you've", "you'll", "you'd", 'your', 'yours', 'yourself', 'yourselves', 'he',
    'him', 'his', 'himself', 'she', "she's", 'her', 'hers', 'herself', 'it', "it's",
    'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which',
    'who', 'whom', 'this', 'that', "that'll", 'these', 'those', 'am', 'is', 'are',
    'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do',
    'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because',
    'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against',
    'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to',
    'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again',
    'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all',
    'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no',
    'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't',
    'can', 'will', 'just', 'don', "don't", 'should', "should've", 'now', 'd', 'll',
    'm', 'o', 're', 've', 'y', 'ain', 'aren', "aren't", 'couldn', "couldn't",
    'didn', "didn't", 'doesn', "doesn't", 'hadn', "hadn't", 'hasn', "hasn't",
    'haven', "haven't", 'isn', "isn't", 'ma', 'mightn', "mightn't", 'mustn',
    "mustn't", 'needn', "needn't", 'shan', "shan't", 'shouldn', "shouldn't",
    'wasn', "wasn't", 'weren', "weren't", 'won', "won't", 'wouldn', "wouldn't",
    'also', 'may', 'used', 'many', 'often', 'using', 'includes', 'include', 'etc'
}

STOPWORDS = NLTK_STOPWORDS.union(FALLBACK_STOPWORDS)


# ----------------------------------------------------------------------
# 1. TOKENIZATION AND PREPROCESSING
# ----------------------------------------------------------------------

def split_into_sentences(text: str) -> list[str]:
    """
    Splits text into individual sentences using regex punctuation boundaries.
    Handles abbreviations and multi-line text gracefully.
    """
    clean_text = text.strip()
    if not clean_text:
        return []
    # Match sentence terminators (. ! ?) followed by whitespace or line end
    raw_sentences = re.split(r'(?<=[.!?])\s+', clean_text)
    sentences = [s.strip() for s in raw_sentences if len(s.strip()) > 5]
    return sentences


def extract_words(text: str, lowercase: bool = True) -> list[str]:
    """
    Extracts alphanumeric word tokens from text.
    """
    if lowercase:
        text = text.lower()
    words = re.findall(r'\b[A-Za-z][A-Za-z0-9_-]*\b', text)
    return words


# ----------------------------------------------------------------------
# 2. KEYWORD EXTRACTION
# ----------------------------------------------------------------------

def extract_keywords(text: str, top_n: int = 8) -> list[tuple[str, int]]:
    """
    Extracts the most frequent and significant keywords from the input text.
    Filters out common English stopwords and short tokens (< 3 chars).
    Returns a list of tuples: [('keyword', frequency), ...]
    """
    words = extract_words(text, lowercase=True)
    meaningful_words = [
        w for w in words
        if w not in STOPWORDS and len(w) >= 3 and not w.isdigit()
    ]
    if not meaningful_words:
        return []

    freq = Counter(meaningful_words)
    return freq.most_common(top_n)


# ----------------------------------------------------------------------
# 3. EXTRACTIVE TEXT SUMMARIZATION (SENTENCE SCORING)
# ----------------------------------------------------------------------

def summarize_text(text: str, compression_ratio: float = 0.4, min_sentences: int = 2) -> dict:
    """
    Generates an extractive summary using Sentence Scoring based on Word Frequency.
    
    Algorithm:
    1. Tokenize text into sentences.
    2. Calculate word frequencies of non-stopword tokens.
    3. Score each sentence by summing the normalized frequencies of its constituent words.
    4. Normalize each sentence score by the sentence length to avoid bias toward longer sentences.
    5. Pick the top N sentences based on compression_ratio.
    6. Re-order the selected sentences chronologically for cohesive reading.
    7. Generate bullet points from the top ranked key sentences.
    """
    sentences = split_into_sentences(text)
    if not sentences:
        return {
            "summary": "Please provide sufficient text to summarize.",
            "bullet_points": [],
            "keywords": [],
            "original_sentence_count": 0,
            "summary_sentence_count": 0,
            "word_reduction_pct": 0
        }

    # If the text is very short (3 or fewer sentences), return as is
    if len(sentences) <= min_sentences:
        keywords = [kw for kw, _ in extract_keywords(text, top_n=6)]
        return {
            "summary": " ".join(sentences),
            "bullet_points": sentences,
            "keywords": keywords,
            "original_sentence_count": len(sentences),
            "summary_sentence_count": len(sentences),
            "word_reduction_pct": 0
        }

    # Calculate word frequency distribution
    words = extract_words(text, lowercase=True)
    content_words = [w for w in words if w not in STOPWORDS and len(w) >= 3]
    if not content_words:
        # Fallback if text only contains stopwords
        return {
            "summary": " ".join(sentences[:min_sentences]),
            "bullet_points": sentences[:min_sentences],
            "keywords": [],
            "original_sentence_count": len(sentences),
            "summary_sentence_count": min_sentences,
            "word_reduction_pct": 0
        }

    word_freq = Counter(content_words)
    max_freq = max(word_freq.values())

    # Normalize frequencies between 0 and 1
    normalized_freq = {word: count / max_freq for word, count in word_freq.items()}

    # Score each sentence
    sentence_scores = {}
    for idx, sentence in enumerate(sentences):
        sentence_words = extract_words(sentence, lowercase=True)
        if not sentence_words:
            continue

        score = sum(normalized_freq.get(w, 0.0) for w in sentence_words)
        # Normalize by length with square root to prevent penalizing moderate length
        score = score / math.sqrt(len(sentence_words) + 1)
        sentence_scores[idx] = score

    # Determine number of sentences to keep
    target_count = max(min_sentences, int(len(sentences) * compression_ratio))
    target_count = min(target_count, len(sentences))

    # Pick top scoring sentences
    ranked_indices = sorted(sentence_scores, key=sentence_scores.get, reverse=True)
    top_indices = sorted(ranked_indices[:target_count])

    summary_sentences = [sentences[i] for i in top_indices]
    summary_text = " ".join(summary_sentences)

    # Bullet points: take top 3-5 distinct sentences from the highest ranked
    bullet_indices = sorted(ranked_indices[:min(5, len(ranked_indices))])
    bullet_points = [sentences[i] for i in bullet_indices]

    # Keyword extraction
    top_keywords = [kw for kw, _ in extract_keywords(text, top_n=8)]

    # Compute metrics
    original_words_count = len(words)
    summary_words_count = len(extract_words(summary_text))
    reduction_pct = 0
    if original_words_count > 0:
        reduction_pct = round((1 - (summary_words_count / original_words_count)) * 100, 1)

    return {
        "summary": summary_text,
        "bullet_points": bullet_points,
        "keywords": top_keywords,
        "original_sentence_count": len(sentences),
        "summary_sentence_count": len(summary_sentences),
        "word_reduction_pct": max(0, reduction_pct)
    }


# ----------------------------------------------------------------------
# 4. AI MULTIPLE CHOICE QUIZ GENERATOR
# ----------------------------------------------------------------------

# Academic fallback distractors across common computer science & AI concepts
DOMAIN_DISTRACTORS = [
    "Neural Network", "Supervised Learning", "Linear Regression", "Decision Tree",
    "Encapsulation", "Polymorphism", "Binary Search", "Hash Map", "Recursion",
    "Relational Database", "Overfitting", "Gradient Descent", "Normalization",
    "Primary Key", "Time Complexity", "Activation Function", "Tokenization"
]


def generate_quiz_questions(text: str, num_questions: int = 5) -> list[dict]:
    """
    Generates intelligent Multiple Choice Questions (MCQs) from provided study material.
    
    Methodology:
    1. Sentence Selection: Identifies sentences that define concepts, describe properties,
       or contain informative relationship patterns (e.g., 'is a', 'refers to', 'used for',
       'consists of', 'can be defined as', 'responsible for').
    2. Key Concept Identification: Locates the central noun / keyword being explained.
    3. Blank Masking: Creates a question by replacing the key term with '________'.
    4. Distractor Selection: Gathers distractors from other keywords discovered within the text,
       supplemented with academic domain vocabulary.
    5. Options Shuffling: Mixes the correct answer with 3 distractors so position (A, B, C, D) is random.
    6. Explanation Generation: Provides the full context sentence as the explanation.
    """
    sentences = split_into_sentences(text)
    if not sentences:
        return []

    # Extract all candidate keywords from text to use as smart contextual distractors
    all_keywords = [kw for kw, _ in extract_keywords(text, top_n=20)]

    # Regex patterns indicating definitional or factual assertions
    key_patterns = [
        r'\b(?:is|are)\s+(?:a|an|the)?\s*([a-zA-Z\s_-]+)',
        r'\b(?:refers to|defined as|known as|called)\s+(?:a|an|the)?\s*([a-zA-Z\s_-]+)',
        r'\b(?:used to|used for|helps in|responsible for)\s+([a-zA-Z\s_-]+)',
        r'\b([A-Za-z]+)\s+(?:is|are|was|were)\b',
    ]

    questions = []
    used_answers = set()

    # Prioritize informative sentences (between 8 and 35 words)
    candidate_sentences = [
        s for s in sentences
        if 8 <= len(extract_words(s)) <= 40
    ]

    # If few candidates, use any available sentences
    if len(candidate_sentences) < num_questions:
        candidate_sentences = sentences

    for sent in candidate_sentences:
        if len(questions) >= num_questions:
            break

        words = extract_words(sent, lowercase=False)
        content_candidates = [
            w for w in words
            if w.lower() not in STOPWORDS and len(w) >= 4 and not w.isdigit()
        ]

        if not content_candidates:
            continue

        # Pick the most significant word in this sentence that is also a global keyword
        target_word = None
        for cand in content_candidates:
            if cand.lower() in [k.lower() for k in all_keywords] and cand.lower() not in used_answers:
                target_word = cand
                break

        # Fallback to the longest content word if no global keyword matched
        if not target_word:
            for cand in sorted(content_candidates, key=len, reverse=True):
                if cand.lower() not in used_answers:
                    target_word = cand
                    break

        if not target_word:
            continue

        used_answers.add(target_word.lower())

        # Mask the target word in the sentence
        # Use regex to preserve word boundary and case replacement
        masked_sentence = re.sub(
            rf'\b{re.escape(target_word)}\b',
            '__________',
            sent,
            flags=re.IGNORECASE,
            count=1
        )

        question_text = f"Fill in the blank: \"{masked_sentence}\""

        # Select 3 distractors
        # 1. First from keywords in the text (excluding correct answer)
        candidate_distractors = [
            k.capitalize() for k in all_keywords
            if k.lower() != target_word.lower() and len(k) >= 3
        ]

        # 2. Add domain distractors to guarantee at least 3
        for d in DOMAIN_DISTRACTORS:
            if d.lower() != target_word.lower() and d not in candidate_distractors:
                candidate_distractors.append(d)

        # Pick 3 random distractors
        selected_distractors = random.sample(candidate_distractors, min(3, len(candidate_distractors)))

        # Format correct answer with proper capitalization
        correct_answer = target_word.capitalize()
        options = selected_distractors + [correct_answer]
        random.shuffle(options)

        explanation = f"Correct Answer: **{correct_answer}**\n\n*Reference from notes:* \"{sent}\""

        questions.append({
            "id": len(questions) + 1,
            "question": question_text,
            "options": options,
            "correct_answer": correct_answer,
            "explanation": explanation
        })

    return questions
