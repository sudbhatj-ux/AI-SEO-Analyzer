
import streamlit as st
import plotly.express as px
import pandas as pd

from src.crawler import fetch_page
from src.seo_anlyzer import analyze_seo
from src.keyword_analyzer import analyze_keywords
from src.ai_optimizer import generate_recommendations

from database.db_manager import (
    create_tables,
    save_analysis,
    get_analysis_history,
    get_analysis_details
)


# Page configuration
st.set_page_config(
    page_title="AI-SEO-Analyzer",
    page_icon="😁",
    layout="wide"
)

create_tables()

st.title("😁 AI-Powered SEO Analyzer")

st.write(
    "Analyse Website SEO, discover important keywords "
    "and generate AI-powered recommendations."
)

st.divider()


# Website URL input
url = st.text_input(
    "Enter Website URL",
    placeholder="https://example.com"
)


# Website analysis
if st.button("Analyse website"):

    if not url.strip():
        st.warning("Please enter a website URL.")

    else:
        try:

            with st.spinner("Crawling website..."):
                page = fetch_page(url)

            st.success("Website fetched successfully!")

            with st.spinner("Performing SEO analysis..."):
                seo_results = analyze_seo(page["soup"], url)

            with st.spinner("Analysing keywords..."):
                keyword_results = analyze_keywords(page["soup"])

            with st.spinner("Generating AI recommendations..."):
                recommendations = generate_recommendations(
                    seo_results,
                    keyword_results
                )

            with st.spinner("Saving analysis to database..."):
                analysis_id = save_analysis(
                    url,
                    seo_results,
                    keyword_results,
                    recommendations
                )

            st.success(
                f"Analysis completed and saved! ID: {analysis_id}"
            )


            # SEO Overview
            st.header("SEO Overview")

            col1, col2, col3, col4 = st.columns(4)

            with col1:
                st.metric(
                    "Title Length",
                    seo_results["title_length"]
                )

            with col2:
                st.metric(
                    "Description Length",
                    seo_results["description_length"]
                )

            with col3:
                st.metric(
                    "H1 Headings",
                    seo_results["h1_count"]
                )

            with col4:
                st.metric(
                    "Total Images",
                    seo_results["total_images"]
                )


            # Keyword Analysis
            st.header("Keyword Analysis")

            st.subheader("Most Frequent Keywords")

            keywords = [
                item[0]
                for item in keyword_results["word_frequency"]
            ]

            frequencies = [
                item[1]
                for item in keyword_results["word_frequency"]
            ]

            keyword_df = pd.DataFrame({
                "keyword": keywords,
                "Frequency": frequencies
            })

            

            if not keyword_df.empty:

                fig = px.bar(
                    keyword_df,
                    x="keyword",
                    y="Frequency",
                    title="Top 10 Most Frequent Keywords",
                    text="Frequency"
                )

                st.plotly_chart(
                    fig,
                    width ="stretch"
                )

            else:
                st.info("No frequent keywords available.")


            # TF-IDF Analysis
            st.subheader("Important Keywords (TF-IDF)")

            important_keywords = keyword_results["important_keywords"]

            tfidf_words = [
                item[0]
                for item in important_keywords
            ]

            tfidf_scores = [
                round(item[1], 3)
                for item in important_keywords
            ]

            tfidf_df = pd.DataFrame({
                "Keyword": tfidf_words,
                "TF-IDF Score": tfidf_scores
            })

            

            if not tfidf_df.empty:

                tfidf_fig = px.bar(
                    tfidf_df,
                    x="Keyword",
                    y="TF-IDF Score",
                    title="Top Important Keywords",
                    text_auto=".3f"
                )

                st.plotly_chart(
                    tfidf_fig,
                    width="stretch"
                )

            else:
                st.info("No important keywords available.")


            # AI Recommendations
            st.header("AI Recommendations")
            st.write(recommendations)


        except Exception as error:
            st.error(f"An error occurred: {error}")


# Website Analysis History
st.divider()

st.header("Website Analysis History")

history = get_analysis_history()

if history:

    history_df = pd.DataFrame(
        history,
        columns=[
            "Analysis ID",
            "Website URL",
            "Analysis Date"
        ]
    )

    st.dataframe(
        history_df,
        width="stretch",
        hide_index=True
    )

else:
    st.info("No previous analyses found.")


# View Previous Analysis
st.divider()

st.header("View Previous Analysis")

if history:

    analysis_ids = [
        item[0]
        for item in history
    ]

    selected_id = st.selectbox(
        "Select Analysis ID",
        analysis_ids
    )

    if st.button("View Analysis"):

        details = get_analysis_details(selected_id)

        if details:

            st.subheader("SEO Results")
            st.json(details["seo_results"])

            st.subheader("Keyword Results")
            st.json(details["keyword_results"])

            st.subheader("AI Recommendations")
            st.write(details["recommendations"])

        else:
            st.warning("Analysis details not found.")

else:
    st.info("No previous analyses available.")
