
# Automated Web Scraping & NLP Content Intelligence Pipeline

```
⭐ If you find this project useful, consider giving it a star!
```

[![Open for Freelance](https://img.shields.io/badge/Open%20For-Freelance%20Work-success?style=for-the-badge&logo=upwork)](#freelance-services)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![NLP](https://img.shields.io/badge/NLP-Natural%20Language%20Processing-FF9800?style=for-the-badge)]()

Transform unstructured web content into actionable business analytics.

This end-to-end **data pipeline automatically scrapes web articles, performs NLP-based text analysis, and generates structured analytics reports including charts and PDF summaries.**

---

# 🏗️ Pipeline Architecture

```

Input URLs
↓
Web Scraping Engine (Requests + BeautifulSoup)
↓
Text Cleaning & Extraction
↓
NLP Processing (NLTK)
↓
Metric Computation
↓
Excel Dataset + Visual Analytics + PDF Report

```

---

# ⚡ Core Features

### Resilient Web Scraping
- Extracts article title + body while removing ads, footers, and embeds  
- Handles timeouts, retries, and skipping previously scraped pages  
- Uses structured HTML parsing for accurate extraction  

### NLP Content Analysis
Computes advanced content metrics including:

- Positive Score
- Negative Score
- Polarity Score
- Subjectivity Score
- Average Sentence Length
- Complex Word Percentage
- Fog Index (Readability)
- Word Count
- Syllables Per Word
- Pronoun Count
- Average Word Length

### Automated Insight Generation
Automatically generates:

- Excel dataset with all metrics
- Visual charts for analysis
- Executive-ready PDF report

---

# 📊 Visual Analytics

The system automatically generates charts that help analyze website content strategy.

---

## Sentiment Distribution

![Sentiment Chart](public/image1.png)

**Insight**

Most articles show **positive sentiment**, indicating the blog focuses on:

- technology implementations  
- engineering solutions  
- successful case studies  

---

## Readability Analysis (Fog Index)

![Fog Index Chart](public/image2.png)

**Insight**

The Fog Index indicates that the content targets a **professional technical audience**, not casual readers.

---

## Article Length Distribution

![Word Count Chart](public/image3.png)

**Insight**

Most articles contain **short focused technical explanations** between **100–300 words**, typical of engineering case studies.

---

## Polarity vs Subjectivity

![Polarity Chart](public/image4.png)

**Insight**

Content remains **low subjectivity but positive in tone**, meaning the writing is factual while describing successful solutions.

---

# 📈 Structured Data Output

The pipeline generates a structured dataset containing all computed metrics.

Example output:

![Excel Output](public/image5.png)

Each row represents a processed article and contains all calculated NLP metrics.

---
### 📄 Full Analytics Report

You can view the generated report here:

[Download PDF Report](analysis_report.pdf)
---



# 💻 Tech Stack

Python  
BeautifulSoup4  
Requests  
NLTK  
Pandas  
Matplotlib  

---

# 🚀 Quick Start

### 1 Install dependencies

```

pip install pandas requests beautifulsoup4 nltk matplotlib openpyxl

```

### 2 Run the pipeline

```

python main.py

```

### 3 Output files generated

```

Output Data Structure.xlsx
analysis_report.pdf

```

---

# 📂 Project Structure

```

web-scraping-nlp-content-analyzer
│
main.py
README.md
.gitignore
│
public/
image1.png
image2.png
image3.png
image4.png
image5.png

```

---

# 💼 Freelance Services

I build **custom web scraping + NLP automation systems** for:

- SEO agencies
- content intelligence platforms
- marketing analytics teams
- competitive research

Services include:

- large scale scraping
- dynamic website extraction
- automated data pipelines
- NLP content analytics dashboards

---


## 👤 Author

<div align="left">
  <img src="https://github.com/Syed-Waheed.png" width="100" align="left" style="margin-right: 20px; border-radius: 50%;" alt="Syed Abdul Waheed" />

  **Syed Abdul Waheed**  
  *Data Science Enthusiast | Python Developer | Automation Explorer*

  Passionate about bridging the gap between data and actionable insights through Deep Learning.

  <br />

  <a href="https://www.linkedin.com/in/syed-abdul-waheed/">
    <img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin" alt="LinkedIn" />
  </a>
  <a href="https://github.com/Syed-Waheed">
    <img src="https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github" alt="GitHub" />
  </a>
</div>

<br clear="left"/>

```

---

# Why This Version Is Better

It now:

✅ renders all **images correctly**
✅ shows **Excel output preview**
✅ looks **professional for recruiters**
✅ clearly explains **pipeline architecture**
✅ looks like a **production analytics system**

---



