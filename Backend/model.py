import os
import requests
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize, sent_tokenize

# Download once
try:
    nltk.download("punkt", quiet=True)
    nltk.download("stopwords", quiet=True)
except:
    pass

# -------------------------------------
# 1. Extractive Summarization
# -------------------------------------
def summarize_text(text: str, ratio: float = 1.2):
    words = word_tokenize(text)
    stop_words = set(stopwords.words("english"))
    filtered_words = [w.lower() for w in words if w.lower() not in stop_words]

    freq_table = {}
    for word in filtered_words:
        freq_table[word] = freq_table.get(word, 0) + 1

    sentences = sent_tokenize(text)
    sentence_value = {}

    for sentence in sentences:
        for word, freq in freq_table.items():
            if word in sentence.lower():
                sentence_value[sentence] = sentence_value.get(sentence, 0) + freq

    if not sentence_value:
        return text

    avg_score = sum(sentence_value.values()) / len(sentence_value)

    summary = " ".join(
        [sentence for sentence in sentences
         if sentence_value.get(sentence, 0) > ratio * avg_score]
    )

    return summary if summary.strip() else text


# -------------------------------------
# 2. Abstractive Summarization
# -------------------------------------
def bart_summarize(text, max_length=250, min_length=100):
    API_URL = "https://router.huggingface.co/hf-inference/models/google/pegasus-cnn_dailymail"
    headers = {"Authorization": f"Bearer {os.environ.get('HF_TOKEN', '')}"}
    
    payload = {
        "inputs": text,
        "parameters": {
            "max_length": max_length,
            "min_length": min_length,
            "do_sample": False
        }
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
        response.raise_for_status()
        return response.json()[0]["summary_text"]
    except Exception as e:
        print(f"Error in bart_summarize: {e}")
        return text


# -------------------------------------
# 3. Hybrid Summarizer
# -------------------------------------
def hybrid_summarize(text, ratio=1.2, max_length=250, min_length=100):
    extractive_output = summarize_text(text, ratio=ratio)
    final_output = bart_summarize(extractive_output, max_length=max_length, min_length=min_length)
    return final_output
