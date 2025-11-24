class PromptGenerator:
    def generate_content_prompt(self, niche: str, topics: dict, hooks: list, hashtags: list) -> str:
        """Hasilkan prompt untuk membuat konten di ChatGPT/LLM lain"""
        return f"""
Buat konten {niche} untuk media sosial (sesuai platform) dengan detail berikut:
- Topik yang harus dibahas: {', '.join([', '.join(topic) for topic in topics.values()])}
- Gunakan hook yang mirip dengan ini: {', '.join([f'"{h[:50]}..."' for h in hooks])}
- Tambahkan storytelling yang menghubungkan topik dengan pengalaman sehari-hari audiens
- Optimalkan untuk SEO dengan kata kunci dari topik
- Sertakan hashtag ini: {', '.join(hashtags)}
- Sesuaikan panjang konten dengan platform (misal: Reel < 15 detik, Postingan Feed 150-300 karakter)
        """.strip()