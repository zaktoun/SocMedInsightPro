import pandas as pd
from core.analyzers.trend_analyzer import TrendAnalyzer
from core.analyzers.hook_analyzer import HookAnalyzer
from core.analyzers.niche_analyzer import NicheAnalyzer  # Akan dibuat serupa
from core.analyzers.prompt_generator import PromptGenerator

class ContentRecommender:
    def __init__(self, data: pd.DataFrame):
        self.data = data
        self.trend_analyzer = TrendAnalyzer(data)
        self.hook_analyzer = HookAnalyzer()
        self.niche_analyzer = NicheAnalyzer(data)
        self.prompt_generator = PromptGenerator()

    def generate_recommendation(self) -> dict:
        """Hasilkan rekomendasi konten lengkap berbasis data"""
        # Ambil data analisis
        top_topics = self.trend_analyzer.identify_topic_trends()
        best_niche = self.niche_analyzer.get_top_niche()
        top_hooks = self.hook_analyzer.get_best_hooks(self.data)
        top_hashtags = self.data.explode("hashtags")["hashtags"].value_counts().head(5).index.tolist()
        best_post_time = self.trend_analyzer.get_best_post_time()  # Tambahkan fungsi di TrendAnalyzer

        # Hasilkan prompt konten
        prompt = self.prompt_generator.generate_content_prompt(
            niche=best_niche,
            topics=top_topics,
            hooks=top_hooks["caption"].tolist(),
            hashtags=top_hashtags
        )

        # Susun rekomendasi
        return {
            "niche_terbaik": best_niche,
            "tren_topik": top_topics,
            "hook_terkuat": top_hooks.to_dict("records"),
            "hashtag_terpopuler": top_hashtags,
            "waktu_posting_terbaik": best_post_time,
            "prompt_konten": prompt,
            "saran_umum": "Gunakan storytelling yang menghubungkan topik tren dengan pengalaman audiens untuk meningkatkan keterlibatan."
        }