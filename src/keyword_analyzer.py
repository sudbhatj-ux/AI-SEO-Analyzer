

import re
from collections import Counter

from sklearn.feature_extraction.text import(
    TfidfVectorizer,
    ENGLISH_STOP_WORDS

)
def analyze_keywords(soup,reference_texts = None,top_n=10):

    text = soup.get_text(separator=" ")

    text = text.lower()

    text = re.sub(r"[^a-z\s]"," ",text)

    words = text.split()

    clean_words =[
        word for word in words
        if word not in ENGLISH_STOP_WORDS and len(word)>1
    ]
    word_frequency = Counter(clean_words)

    bigrams = [
        f"{clean_words[i]} {clean_words[i+1]}"
        for i in range(len(clean_words) - 1)
    ]
    bigram_frequency = Counter(bigrams)


   
   
   
    clean_text = " ".join(clean_words)

    if not clean_words:
        return{
            "total_words":len(words),
            "unique_words":0,
            "word_frequency":[],
            "common_phrases":[],
            "important_keywords":[]
        }


    documents = [clean_text]
    if reference_texts:
        for reference in reference_texts:
            reference= reference.lower()
            reference = re.sub(r"[^ a-z\s]", " ",reference)
            reference_words= [
                word for word in reference.split()
                if word not in ENGLISH_STOP_WORDS and len(word)>1
            ]
            documents.append(" ".join(reference_words))

    vectorizer = TfidfVectorizer(
        ngram_range=(1,2)
    )
    tfidf_matrix = vectorizer.fit_transform(documents)
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf_matrix[0].toarray()[0]




    ranked_keywords = sorted(
        zip(feature_names,scores),
        key = lambda  x: x[1],
        reverse = True
    )

    return{
        "total_words": len(words),
    
        "unique_words":len(set(clean_words)),
        "word_frequency": word_frequency.most_common(top_n),
        "common_phrases": bigram_frequency.most_common(top_n),
        "important_keywords": ranked_keywords[:top_n]

    }



    





























