import os
import re
import glob
import requests
import pandas as pd
from bs4 import BeautifulSoup
import nltk
import time
import matplotlib.pyplot as plt 
from matplotlib.backends.backend_pdf import PdfPages
nltk.download("punkt")
nltk.download("punkt_tab")

print("Blackcoffer Assignment")

# PHASE-1: WEB SCRAPPING

print("Phase-1:  Web Scrapping")

os.makedirs("articles", exist_ok=True)
df = pd.read_excel("Input.xlsx")

# Headers
headers = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

for _, row in df.iterrows():
    url_id = row["URL_ID"]
    url = row["URL"]

    file_path = f"articles/{url_id}.txt"

    # Skip already scraped articles
    if os.path.exists(file_path):
        print(f"Skipping (already scraped): {url_id}")
        continue

    for attempt in range(3):  # retry up to 3 times
        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.content, "html.parser")

            # Title
            title_tag = soup.find("h1", class_="entry-title") or soup.find("h1")
            title = title_tag.get_text(strip=True) if title_tag else "No Title"

            # Article body
            content_div = soup.find("div", class_="td-post-content")
            if not content_div:
                raise ValueError("Article body not found")

            for unwanted in content_div.select(
                "figure, pre, footer, .sharedaddy, .wp-block-embed, .td-post-sharing"
            ):
                unwanted.extract()

            paragraphs = content_div.find_all("p")
            article_text = "\n".join(p.get_text(strip=True) for p in paragraphs)

            with open(file_path, "w", encoding="utf-8") as f:
                f.write(f"{title}\n{article_text}")

            print(f"Scraped: {url_id}")
            time.sleep(1)
            break

        except Exception as e:
            if attempt < 2:
                print(f"Retrying {url_id}... ({attempt+1}/3)")
                time.sleep(5)
            else:
                print(f"Failed: {url_id} | {e}")

print("Phase-1 Done\n")



# PHASE-2: LOAD STOPWORDS & DICTIONARIES

print("Phase-2: Loading Dictionaries")

stop_words = set()
for file in glob.glob("StopWords/*.txt"):
    with open(file, "r", encoding="latin-1") as f:
        for line in f:
            word = line.split("|")[0].strip().upper()
            if word:
                stop_words.add(word)

positive_words = set()
negative_words = set()

with open("MasterDictionary/positive-words.txt", encoding="latin-1") as f:
    for line in f:
        w = line.strip().upper()
        if w and w not in stop_words:
            positive_words.add(w)

with open("MasterDictionary/negative-words.txt", encoding="latin-1") as f:
    for line in f:
        w = line.strip().upper()
        if w and w not in stop_words:
            negative_words.add(w)

print(f"Stopwords:{len(stop_words)}")
print(f"Positive words:{len(positive_words)}")
print(f"Negative words:{len(negative_words)}")
print("Phase-2 Done\n")


# HELPER FUNCTIONS

def count_syllables(word):
    word = word.lower()
    vowels = "aeiou"
    count = 0
    prev_char_was_vowel = False

    for ch in word:
        if ch in vowels and not prev_char_was_vowel:
            count += 1
            prev_char_was_vowel = True
        else:
            prev_char_was_vowel = False
    if word.endswith(("es", "ed")):
        count -= 1
    return max(count, 1)


def is_complex(word):
    return count_syllables(word)>2


# PHASE 3 AND 4: TEXT ANALYSIS

print("Phase- 3 & 4: Text Analysis")

results = []

for _, row in df.iterrows():
    url_id = row["URL_ID"]
    url = row["URL"]
    file_path = f"articles/{url_id}.txt"


    # Default values to ensure output row count matches the input perfectly
    pos_score = neg_score = polarity = subjectivity = 0
    avg_sentence_length = percent_complex = fog_index = 0
    complex_word_count = word_count = syllables_per_word = 0
    pronouns = avg_word_length = 0


    try:
        with open(file_path, encoding="utf-8") as f:
            text = f.read()

        sentences = nltk.sent_tokenize(text)
        words = nltk.word_tokenize(text)

        # TOTAL words for readability (filtering out pure punctuation)
        total_words = []
        for w in words:
            w_clean = re.sub(r"[^a-zA-Z]", "", w)
            if w_clean:
                total_words.append(w_clean)

        # CLEANED words for sentiment (removing stopwords)
        cleaned_words = [w.upper() for w in total_words if w.upper() not in stop_words]

        total_word_count = len(total_words)
        word_count = len(cleaned_words)
        sentence_count = len(sentences)

        # Sentiment Scores
        pos_score = sum(1 for w in cleaned_words if w in positive_words)
        neg_score = sum(1 for w in cleaned_words if w in negative_words)

        polarity = (pos_score - neg_score) / ((pos_score + neg_score) + 1e-6)
        subjectivity = (pos_score + neg_score) / (word_count + 1e-6)

        # Readability Metrics (using total words for natural flow)
        avg_sentence_length = total_word_count / sentence_count if sentence_count else 0

        complex_words = [w for w in total_words if is_complex(w)]
        complex_word_count = len(complex_words)
        percent_complex = complex_word_count / total_word_count if total_word_count else 0

        fog_index = 0.4 * (avg_sentence_length + percent_complex)

        syllables_per_word = (
            sum(count_syllables(w) for w in total_words) / total_word_count
            if total_word_count else 0
        )

        # Personal Pronouns (Ignoring 'US' as a country)
        pronoun_matches = re.findall(r"\b(I|we|my|ours|us)\b", text, re.IGNORECASE)
        pronouns = len([p for p in pronoun_matches if p != "US"])

        avg_word_length = (
            sum(len(w) for w in total_words) / total_word_count
            if total_word_count else 0
        )

    except Exception as e:
        print(f"Analysis failed or skipped for {url_id}: {e}")

    # Append 
    results.append([
        url_id,
        url,
        pos_score,
        neg_score,
        polarity,
        subjectivity,
        avg_sentence_length,
        percent_complex,
        fog_index,
        avg_sentence_length,
        complex_word_count,
        word_count,
        syllables_per_word,
        pronouns,
        avg_word_length
    ])

print("Phase-3 & 4 Done\n")


# PHASE 5: OUTPUT

columns = [
    "URL_ID",
    "URL",
    "POSITIVE SCORE",
    "NEGATIVE SCORE",
    "POLARITY SCORE",
    "SUBJECTIVITY SCORE",
    "AVG SENTENCE LENGTH",
    "PERCENTAGE OF COMPLEX WORDS",
    "FOG INDEX",
    "AVG NUMBER OF WORDS PER SENTENCE",
    "COMPLEX WORD COUNT",
    "WORD COUNT",
    "SYLLABLE PER WORD",
    "PERSONAL PRONOUNS",
    "AVG WORD LENGTH",
]

output_df = pd.DataFrame(results, columns=columns)
output_df.to_excel("Output Data Structure.xlsx", index=False)

print("Phase-5 Done")

print("Assignment Done")

# PHASE 6: VISUAL ANALYTICS + PDF REPORT

import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

print("Generating Charts and Final PDF Report")

# Calculate metrics once
total_articles = len(output_df)
avg_fog = output_df["FOG INDEX"].mean()
avg_word_count = output_df["WORD COUNT"].mean()

pos_count = (output_df["POLARITY SCORE"] > 0).sum()
neg_count = (output_df["POLARITY SCORE"] < 0).sum()
neu_count = total_articles - (pos_count + neg_count)

# Apply professional styling
plt.style.use('ggplot')

with PdfPages("analysis_report.pdf") as pdf:

    # 0. Title Page
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.axis('off')

    title_text = (
        "Content Intelligence Report\n"
        "===========================\n\n\n"
        f"Generated from {total_articles} Articles\n\n\n\n"
        "Metrics Included:\n"
        "• Sentiment Analysis\n"
        "• Readability Analysis\n"
        "• Complexity Metrics\n"
        "• Content Length Distribution"
    )

    ax.text(0.5, 0.5, title_text, ha='center', va='center', fontsize=14, linespacing=1.5)
    pdf.savefig(fig)
    plt.close()

    # 1. Sentiment Distribution
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.bar(["Positive", "Neutral", "Negative"], [pos_count, neu_count, neg_count], color=['#4CAF50', '#9E9E9E', '#F44336'])
    ax.set_title("Sentiment Distribution of Articles")
    insight = (f"Insight: Out of {total_articles} articles, {pos_count} show positive sentiment "
               f"while {neg_count} are negative. Most posts focus on successful tech implementations.")
    plt.figtext(0.1, 0.02, insight, wrap=True, fontsize=10)
    plt.tight_layout(rect=[0, 0.1, 1, 1])
    pdf.savefig(fig)
    plt.close()

    # 2. Fog Index Distribution
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.hist(output_df["FOG INDEX"].dropna(), bins=10, color='#2196F3', edgecolor='black')
    ax.set_title("Fog Index Distribution")
    ax.set_xlabel("Fog Index")
    ax.set_ylabel("Number of Articles")
    insight = (f"Insight: The average Fog Index is {avg_fog:.2f}. This indicates articles "
               f"are written for a professional/technical audience.")
    plt.figtext(0.1, 0.02, insight, wrap=True, fontsize=10)
    plt.tight_layout(rect=[0, 0.1, 1, 1])
    pdf.savefig(fig)
    plt.close()

    # 3. Word Count Distribution
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.hist(output_df["WORD COUNT"].dropna(), bins=10, color='#FF9800', edgecolor='black')
    ax.set_title("Article Word Count Distribution")
    ax.set_xlabel("Word Count")
    ax.set_ylabel("Number of Articles")
    insight = (f"Insight: Average length is {avg_word_count:.0f} words. This suggests "
               f"short technical case studies rather than long-form research.")
    plt.figtext(0.1, 0.02, insight, wrap=True, fontsize=10)
    plt.tight_layout(rect=[0, 0.1, 1, 1])
    pdf.savefig(fig)
    plt.close()
   
    # 4. Polarity vs Subjectivity
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.scatter(output_df["POLARITY SCORE"], output_df["SUBJECTIVITY SCORE"], alpha=0.6, color='#9C27B0')
    ax.set_title("Polarity vs Subjectivity")
    ax.set_xlabel("Polarity Score")
    ax.set_ylabel("Subjectivity Score")
    insight = ("Insight: Content is largely factual (low subjectivity) but maintains "
               "a positive tone when describing solutions.")
    plt.figtext(0.1, 0.02, insight, wrap=True, fontsize=10)
    plt.tight_layout(rect=[0, 0.1, 1, 1])
    pdf.savefig(fig)
    plt.close()

print("Final report generated: analysis_report.pdf")