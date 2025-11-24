import pandas as pd
import matplotlib.pyplot as plt
from gensim.models import LdaModel
from gensim.corpora import Dictionary
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords")
stop_words = stopwords.words("indonesian") + stopwords.words("english")

class TrendAnalyzer:
    def __init__(self, data: pd.DataFrame):
        self.data = data

    def identify_topic_trends(self, num_topics: int = 5) -> dict:
        """Identifikasi topik tren menggunakan LDA"""
        # Bersihkan teks caption
        self.data["clean_caption"] = self.data["caption"].str.lower().str.replace(r"[^\w\s]", "")
        self.data["clean_caption"] = self.data["clean_caption"].apply(
            lambda x: [word for word in x.split() if word not in stop_words]
        )

        # Buat dictionary dan korpus
        dictionary = Dictionary(self.data["clean_caption"])
        corpus = [dictionary.doc2bow(text) for text in self.data["clean_caption"]]

        # Latih model LDA
        lda = LdaModel(corpus, num_topics=num_topics, id2word=dictionary, random_state=100)
        topics = {f"topic_{i+1}": [word for word, _ in lda.show_topic(i, topn=5)] for i in range(num_topics)}
        return topics

    def plot_trend_over_time(self, metric: str = "likes") -> None:
        """Plot tren metrik (likes/comments/views) selama waktu"""
        self.data["month"] = self.data["timestamp"].dt.to_period("M")
        trend_data = self.data.groupby("month")[metric].mean().reset_index()
        
        plt.figure(figsize=(10, 4))
        plt.plot(trend_data["month"].astype(str), trend_data[metric], marker="o")
        plt.title(f"Tren Rata-rata {metric.capitalize()} per Bulan")
        plt.xticks(rotation=45)
        plt.show()