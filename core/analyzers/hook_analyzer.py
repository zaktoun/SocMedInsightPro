from transformers import pipeline
import pandas as pd

class HookAnalyzer:
    def __init__(self):
        # Model BERT untuk klasifikasi apakah teks adalah hook yang bagus
        self.classifier = pipeline(
            "text-classification",
            model="indobenchmark/indobert-base-p1",
            tokenizer="indobenchmark/indobert-base-p1",
            top_k=None
        )
        # Kata kunci hook umum (misal: tanya, kejutan, tips)
        self.hook_keywords = ["apa", "bagaimana", "jangan salah", "rahasia", "tips", "cara", "kejutan"]

    def score_hook_strength(self, caption: str) -> float:
        """Nilai kekuatan hook pada awal caption (0-1)"""
        # Ambil 50 karakter pertama (tempat hook biasanya berada)
        hook_text = caption[:50].strip()
        if not hook_text:
            return 0.0

        # Cek kata kunci hook
        keyword_count = sum(1 for word in self.hook_keywords if word in hook_text.lower())
        
        # Klasifikasi emosi/keseruan dengan BERT
        results = self.classifier(hook_text)[0]
        positive_score = next((res["score"] for res in results if res["label"] == "positive"), 0.0)
        
        # Hitung skor total (gabungan kata kunci dan skor positif)
        total_score = (keyword_count * 0.3) + (positive_score * 0.7)
        return round(total_score, 2)

    def get_best_hooks(self, data: pd.DataFrame, top_n: int = 3) -> pd.DataFrame:
        """Ambil postingan dengan hook terkuat"""
        data["hook_score"] = data["caption"].apply(self.score_hook_strength)
        return data.sort_values("hook_score", ascending=False)[["caption", "hook_score", "likes"]].head(top_n)