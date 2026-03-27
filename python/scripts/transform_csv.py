from pathlib import Path
import pandas as pd
import re
from collections import Counter

# Paths
base_dir = Path(__file__).parent.parent
input_csv = base_dir / "data" / "text.csv"
output_csv = base_dir / "output" / "wordcloud_ready.csv"

# Ensure output dir exists
output_csv.parent.mkdir(parents=True, exist_ok=True)

# Read CSV
df = pd.read_csv(input_csv)

# Get text from first row
text = df.loc[0, "text"]

# Clean and extract words
words = re.findall(r'\b[a-z]+\b', text.lower())

# Basic stopwords
stopwords = {
    "the","and","is","in","on","a","an","of","to","it","that","this","are","as",
    "with","for","be","by","or","you","your","they","their","we","i","he","she",
    "have","has","had","do","does","did","but","not","so","if","at","from","into",
    "about","what","when","where","which","who","whom","why","how","can","could",
    "would","should","there","here","than","then","them","these","those","also"
}

# Filter stopwords and short words
filtered_words = [w for w in words if w not in stopwords and len(w) > 2]

# Count word frequencies
word_counts = Counter(filtered_words)

# Convert to DataFrame
df_freq = pd.DataFrame(word_counts.items(), columns=["word", "frequency"])

# Sort by frequency
df_freq = df_freq.sort_values(by="frequency", ascending=False)

# Save to CSV
df_freq.to_csv(output_csv, index=False)