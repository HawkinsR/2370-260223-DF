# Example Solutions: Collections Module - Text Analytics

These are example solutions for the e009 Collections exercise (Collaborative Project).

---

## Solution: models.py

```python
"""Data models using namedtuple."""

from collections import namedtuple

# Word frequency data
WordFrequency = namedtuple('WordFrequency', ['word', 'count', 'percentage'])

# N-gram data
NGram = namedtuple('NGram', ['tokens', 'count'])

# Document statistics
DocumentStats = namedtuple('DocumentStats', [
    'word_count',
    'unique_words',
    'sentence_count',
    'avg_word_length',
    'avg_sentence_length'
])

# Complete analysis result
AnalysisResult = namedtuple('AnalysisResult', [
    'document_stats',
    'top_words',
    'top_bigrams',
    'top_trigrams',
    'readability_score'
])
```

---

## Solution: tokenizer.py

```python
"""Text tokenization utilities."""

import re
from collections import Counter
from typing import List, Set


# Default stopwords
STOPWORDS: Set[str] = {
    'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
    'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'been',
    'be', 'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would',
    'could', 'should', 'may', 'might', 'must', 'shall', 'can', 'need',
    'it', 'its', 'this', 'that', 'these', 'those', 'i', 'you', 'he',
    'she', 'we', 'they', 'what', 'which', 'who', 'whom', 'their', 'there'
}


def tokenize(text: str) -> List[str]:
    """
    Split text into words.
    
    - Convert to lowercase
    - Remove punctuation
    - Remove extra whitespace
    
    Args:
        text: Input text
        
    Returns:
        List of words
    """
    # Convert to lowercase
    text = text.lower()
    
    # Replace non-alphanumeric with spaces
    text = re.sub(r'[^a-z0-9\s]', ' ', text)
    
    # Split and filter empty strings
    words = text.split()
    
    return words


def get_sentences(text: str) -> List[str]:
    """
    Split text into sentences.
    
    - Handle abbreviations (Dr., Mr., etc.)
    - Handle multiple punctuation
    
    Args:
        text: Input text
        
    Returns:
        List of sentences
    """
    # Common abbreviations that shouldn't end sentences
    abbrevs = r'\b(Mr|Mrs|Ms|Dr|Prof|Sr|Jr|vs|etc|Inc|Ltd|Corp)\.'
    
    # Temporarily replace abbreviation periods
    text = re.sub(abbrevs, r'\1<PERIOD>', text)
    
    # Split on sentence-ending punctuation
    sentences = re.split(r'[.!?]+', text)
    
    # Restore periods and clean up
    sentences = [s.replace('<PERIOD>', '.').strip() for s in sentences]
    
    # Filter empty sentences
    sentences = [s for s in sentences if s]
    
    return sentences


def get_ngrams(words: List[str], n: int) -> List[tuple]:
    """
    Generate n-grams from a list of words.
    
    Args:
        words: List of words
        n: N-gram size (2 for bigrams, 3 for trigrams, etc.)
        
    Returns:
        List of tuples
    """
    if len(words) < n:
        return []
    
    ngrams = []
    for i in range(len(words) - n + 1):
        ngram = tuple(words[i:i + n])
        ngrams.append(ngram)
    
    return ngrams


def remove_stopwords(words: List[str], stopwords: Set[str] = None) -> List[str]:
    """
    Remove common stopwords from word list.
    
    Args:
        words: List of words
        stopwords: Set of stopwords to remove (uses default if None)
        
    Returns:
        Filtered list of words
    """
    if stopwords is None:
        stopwords = STOPWORDS
    
    return [w for w in words if w not in stopwords and len(w) > 1]
```

---

## Solution: analyzer.py

```python
"""Main text analyzer class."""

from collections import Counter, defaultdict
from typing import List, Dict

from models import WordFrequency, NGram, DocumentStats, AnalysisResult
from tokenizer import tokenize, get_sentences, get_ngrams, remove_stopwords
from metrics import calculate_readability


class TextAnalyzer:
    """Analyzes text documents for various metrics."""
    
    def __init__(self, text: str):
        """
        Initialize analyzer with text.
        
        Args:
            text: The text to analyze
        """
        self.text = text
        self.words = tokenize(text)
        self.sentences = get_sentences(text)
        self.word_counter = Counter(self.words)
    
    def get_word_frequencies(
        self, 
        top_n: int = 20, 
        exclude_stopwords: bool = True
    ) -> List[WordFrequency]:
        """
        Get top N word frequencies.
        
        Args:
            top_n: Number of top words to return
            exclude_stopwords: Whether to exclude common words
            
        Returns:
            List of WordFrequency namedtuples
        """
        if exclude_stopwords:
            filtered = remove_stopwords(self.words)
            counter = Counter(filtered)
        else:
            counter = self.word_counter
        
        total = sum(counter.values())
        
        result = []
        for word, count in counter.most_common(top_n):
            pct = (count / total * 100) if total > 0 else 0
            result.append(WordFrequency(word, count, round(pct, 2)))
        
        return result
    
    def get_bigrams(self, top_n: int = 10) -> List[NGram]:
        """
        Get top N bigrams (2-word phrases).
        
        Args:
            top_n: Number of top bigrams to return
            
        Returns:
            List of NGram namedtuples
        """
        filtered = remove_stopwords(self.words)
        bigrams = get_ngrams(filtered, 2)
        counter = Counter(bigrams)
        
        return [NGram(tokens, count) for tokens, count in counter.most_common(top_n)]
    
    def get_trigrams(self, top_n: int = 10) -> List[NGram]:
        """
        Get top N trigrams (3-word phrases).
        
        Args:
            top_n: Number of top trigrams to return
            
        Returns:
            List of NGram namedtuples
        """
        filtered = remove_stopwords(self.words)
        trigrams = get_ngrams(filtered, 3)
        counter = Counter(trigrams)
        
        return [NGram(tokens, count) for tokens, count in counter.most_common(top_n)]
    
    def get_document_stats(self) -> DocumentStats:
        """
        Calculate overall document statistics.
        
        Returns:
            DocumentStats namedtuple
        """
        word_count = len(self.words)
        unique_words = len(set(self.words))
        sentence_count = len(self.sentences)
        
        avg_word_length = (
            sum(len(w) for w in self.words) / word_count
            if word_count > 0 else 0
        )
        
        avg_sentence_length = (
            word_count / sentence_count
            if sentence_count > 0 else 0
        )
        
        return DocumentStats(
            word_count=word_count,
            unique_words=unique_words,
            sentence_count=sentence_count,
            avg_word_length=round(avg_word_length, 2),
            avg_sentence_length=round(avg_sentence_length, 2)
        )
    
    def get_word_length_distribution(self) -> Dict[int, List[str]]:
        """
        Group words by length.
        
        Returns:
            defaultdict mapping length to list of words
        """
        distribution = defaultdict(list)
        
        for word in set(self.words):  # Use set to avoid duplicates
            distribution[len(word)].append(word)
        
        return dict(distribution)
    
    def analyze(self) -> AnalysisResult:
        """
        Run complete analysis.
        
        Returns:
            AnalysisResult namedtuple
        """
        return AnalysisResult(
            document_stats=self.get_document_stats(),
            top_words=self.get_word_frequencies(10),
            top_bigrams=self.get_bigrams(5),
            top_trigrams=self.get_trigrams(5),
            readability_score=calculate_readability(self)
        )
```

---

## Solution: metrics.py

```python
"""Readability metrics calculations."""

import re


def count_syllables(word: str) -> int:
    """
    Count syllables in a word using vowel groups.
    
    Args:
        word: The word to count syllables for
        
    Returns:
        Estimated syllable count
    """
    word = word.lower()
    
    # Handle empty strings
    if len(word) == 0:
        return 0
    
    # Count vowel groups
    vowels = 'aeiouy'
    count = 0
    prev_was_vowel = False
    
    for char in word:
        is_vowel = char in vowels
        if is_vowel and not prev_was_vowel:
            count += 1
        prev_was_vowel = is_vowel
    
    # Handle silent e
    if word.endswith('e') and count > 1:
        count -= 1
    
    # Every word has at least one syllable
    return max(1, count)


def flesch_reading_ease(word_count: int, sentence_count: int, syllable_count: int) -> float:
    """
    Calculate Flesch Reading Ease score.
    
    Formula: 206.835 - 1.015 * (words/sentences) - 84.6 * (syllables/words)
    
    Score interpretation:
    - 90-100: Very easy (5th grade)
    - 60-70: Standard (8th-9th grade)
    - 30-50: Difficult (college)
    - 0-30: Very difficult (college graduate)
    
    Args:
        word_count: Total words
        sentence_count: Total sentences
        syllable_count: Total syllables
        
    Returns:
        Flesch Reading Ease score
    """
    if word_count == 0 or sentence_count == 0:
        return 0.0
    
    asl = word_count / sentence_count  # Average sentence length
    asw = syllable_count / word_count  # Average syllables per word
    
    score = 206.835 - (1.015 * asl) - (84.6 * asw)
    
    return round(max(0, min(100, score)), 2)


def calculate_readability(analyzer) -> dict:
    """
    Calculate readability metrics for an analyzed document.
    
    Args:
        analyzer: TextAnalyzer instance
        
    Returns:
        Dict with readability scores and interpretation
    """
    # Count total syllables
    syllable_count = sum(count_syllables(w) for w in analyzer.words)
    
    word_count = len(analyzer.words)
    sentence_count = len(analyzer.sentences)
    
    fre_score = flesch_reading_ease(word_count, sentence_count, syllable_count)
    
    # Interpret the score
    if fre_score >= 90:
        level = "Very Easy (5th grade)"
    elif fre_score >= 70:
        level = "Easy (6th-7th grade)"
    elif fre_score >= 60:
        level = "Standard (8th-9th grade)"
    elif fre_score >= 50:
        level = "Fairly Difficult (10th-12th grade)"
    elif fre_score >= 30:
        level = "Difficult (College)"
    else:
        level = "Very Difficult (College Graduate)"
    
    return {
        'flesch_reading_ease': fre_score,
        'interpretation': level,
        'word_count': word_count,
        'sentence_count': sentence_count,
        'syllable_count': syllable_count
    }
```

---

## Solution: reports.py

```python
"""Report generation utilities."""

from collections import OrderedDict
from datetime import datetime
from typing import List

from models import AnalysisResult, WordFrequency


def generate_text_report(analysis: AnalysisResult, output_path: str) -> None:
    """
    Generate a formatted text report.
    
    Args:
        analysis: AnalysisResult namedtuple
        output_path: Path to save the report
    """
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("=" * 50 + "\n")
        f.write("       TEXT ANALYSIS REPORT\n")
        f.write("=" * 50 + "\n\n")
        
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        
        # Document Statistics
        stats = analysis.document_stats
        f.write("DOCUMENT STATISTICS\n")
        f.write("-" * 30 + "\n")
        f.write(f"Word Count: {stats.word_count}\n")
        f.write(f"Unique Words: {stats.unique_words}\n")
        f.write(f"Sentence Count: {stats.sentence_count}\n")
        f.write(f"Avg Word Length: {stats.avg_word_length} chars\n")
        f.write(f"Avg Sentence Length: {stats.avg_sentence_length} words\n\n")
        
        # Top Words
        f.write("TOP WORDS\n")
        f.write("-" * 30 + "\n")
        for i, wf in enumerate(analysis.top_words, 1):
            f.write(f"{i:2}. {wf.word}: {wf.count} ({wf.percentage}%)\n")
        f.write("\n")
        
        # Top Bigrams
        f.write("TOP BIGRAMS\n")
        f.write("-" * 30 + "\n")
        for i, ng in enumerate(analysis.top_bigrams, 1):
            phrase = ' '.join(ng.tokens)
            f.write(f"{i}. \"{phrase}\" ({ng.count})\n")
        f.write("\n")
        
        # Top Trigrams
        f.write("TOP TRIGRAMS\n")
        f.write("-" * 30 + "\n")
        for i, ng in enumerate(analysis.top_trigrams, 1):
            phrase = ' '.join(ng.tokens)
            f.write(f"{i}. \"{phrase}\" ({ng.count})\n")
        f.write("\n")
        
        # Readability
        f.write("READABILITY\n")
        f.write("-" * 30 + "\n")
        rs = analysis.readability_score
        f.write(f"Flesch Reading Ease: {rs['flesch_reading_ease']}\n")
        f.write(f"Interpretation: {rs['interpretation']}\n")
    
    print(f"Report saved to {output_path}")


def generate_word_cloud_data(word_frequencies: List[WordFrequency]) -> OrderedDict:
    """
    Prepare data for word cloud visualization.
    
    Args:
        word_frequencies: List of WordFrequency namedtuples
        
    Returns:
        OrderedDict of word -> weight (ordered by frequency)
    """
    return OrderedDict((wf.word, wf.count) for wf in word_frequencies)


def generate_frequency_table(word_frequencies: List[WordFrequency]) -> str:
    """
    Generate a formatted frequency table.
    
    Args:
        word_frequencies: List of WordFrequency namedtuples
        
    Returns:
        Formatted table string
    """
    lines = []
    lines.append("+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 10 + "+")
    lines.append(f"| {'Word':<18} | {'Count':>8} | {'%':>8} |")
    lines.append("+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 10 + "+")
    
    for wf in word_frequencies:
        lines.append(f"| {wf.word:<18} | {wf.count:>8} | {wf.percentage:>7.2f}% |")
    
    lines.append("+" + "-" * 20 + "+" + "-" * 10 + "+" + "-" * 10 + "+")
    
    return "\n".join(lines)
```

---

## Solution: __main__.py

```python
"""Entry point for the text analyzer."""

import sys
from pathlib import Path

from analyzer import TextAnalyzer
from reports import generate_text_report, generate_frequency_table


def main():
    """Main entry point."""
    # Get input file
    if len(sys.argv) < 2:
        print("Usage: python -m text_analytics <input_file> [output_dir]")
        sys.exit(1)
    
    input_file = sys.argv[1]
    output_dir = Path(sys.argv[2] if len(sys.argv) > 2 else 'output')
    output_dir.mkdir(exist_ok=True)
    
    # Read input file
    print(f"Analyzing: {input_file}")
    with open(input_file, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Analyze
    analyzer = TextAnalyzer(text)
    result = analyzer.analyze()
    
    # Print summary to console
    print("\n" + "=" * 50)
    print("ANALYSIS SUMMARY")
    print("=" * 50)
    
    stats = result.document_stats
    print(f"\nDocument Stats:")
    print(f"  Words: {stats.word_count}")
    print(f"  Unique: {stats.unique_words}")
    print(f"  Sentences: {stats.sentence_count}")
    
    print(f"\nTop 10 Words:")
    print(generate_frequency_table(result.top_words))
    
    print(f"\nTop 5 Bigrams:")
    for ng in result.top_bigrams:
        print(f"  \"{' '.join(ng.tokens)}\" ({ng.count})")
    
    rs = result.readability_score
    print(f"\nReadability: {rs['flesch_reading_ease']} - {rs['interpretation']}")
    
    # Save report
    report_path = output_dir / 'analysis_report.txt'
    generate_text_report(result, str(report_path))
    
    print(f"\nFull report saved to: {report_path}")


if __name__ == "__main__":
    main()
```

---

## Expected Output

```
$ python -m text_analytics samples/sample_article.txt

==================================================
ANALYSIS SUMMARY
==================================================

Document Stats:
  Words: 523
  Unique: 287
  Sentences: 32

Top 10 Words:
+--------------------+----------+----------+
| Word               |    Count |        % |
+--------------------+----------+----------+
| data               |       15 |    2.87% |
| analysis           |       12 |    2.29% |
| python             |       10 |    1.91% |
| learning           |        8 |    1.53% |
| machine            |        7 |    1.34% |
| ...                |      ... |      ... |
+--------------------+----------+----------+

Top 5 Bigrams:
  "machine learning" (5)
  "data analysis" (4)
  "python programming" (3)

Readability: 58.2 - Standard (8th-9th grade)

Full report saved to: output/analysis_report.txt
```
