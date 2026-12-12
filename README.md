# AI-Powered SEO Analyzer

An AI-powered web application that analyses website SEO, identifies important keywords, and generates practical recommendations for improving website content.

## Features

- **Website Crawling:** Fetches website HTML using Python Requests and BeautifulSoup.
- **SEO Analysis:** Evaluates page titles, meta descriptions, H1 headings, images, and links.
- **Keyword Analysis:** Identifies frequent keywords and important terms using TF-IDF.
- **AI Recommendations:** Uses a locally running Ollama model (Qwen 2.5 1.5B) to explain SEO findings and suggest improvements.
- **Data Storage:** Stores website analysis history using SQLite.
- **Dashboard:** Displays SEO metrics, keyword charts, and previous analysis results using Streamlit and Plotly.

## Technologies Used

- Python
- Streamlit
- BeautifulSoup
- Scikit-learn
- Pandas
- Plotly
- SQLite
- Ollama – Qwen 2.5 1.5B

## Project Structure

```text
AI-SEO-Analyzer/
├── src/
│   ├── crawler.py
│   ├── seo_anlyzer.py
│   ├── keyword_analyzer.py
│   └── ai_optimizer.py
├── database/
│   └── db_manager.py
├── reports/
├── app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:

   `git clone YOUR_GITHUB_REPOSITORY_URL`

2. Navigate into the project folder.

3. Create and activate a virtual environment.

4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Install Ollama and download the model:

   `ollama pull qwen2.5:1.5b`

6. Start Ollama:

   `ollama serve`

7. Start the application:

   `python -m streamlit run app.py`

## Usage

1. Open the application in your browser.
2. Enter a website URL.
3. Click **Analyse website**.
4. View SEO metrics, keyword analysis, and AI recommendations.
5. Browse previous analyses through the history section.

## Database

SQLite is used to store website analysis results, keyword data, and AI recommendations for future retrieval.

## Future Improvements

- Advanced SEO scoring.
- Competitor website comparison.
- PDF report generation.
- Improved AI-based content recommendations.

## Author

Add your name and contact details here.

