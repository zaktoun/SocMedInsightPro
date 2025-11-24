from dotenv import load_dotenv
from core.platform_scrapers.instagram import InstagramScraper
from core.platform_scrapers.tiktok import TikTokScraper  # Tambahkan implementasi
from core.data_manager import DataManager
from core.recommender import ContentRecommender
import pandas as pd

load_dotenv()

def main():
    # 1. Ambil data dari beberapa platform
    ig_scraper = InstagramScraper()
    ig_data = ig_scraper.get_post_metadata(username="akun_publik_anda", max_posts=30)

    tiktok_scraper = TikTokScraper()
    tiktok_data = tiktok_scraper.get_video_metadata(username="akun_tiktok_anda", max_videos=30)

    # Gabungkan data dari semua platform
    all_data = pd.concat([ig_data, tiktok_data], ignore_index=True)

    # 2. Simpan data ke database lokal
    data_manager = DataManager()
    data_manager.save_data(all_data, table_name="socmed_data")

    # 3. Hasilkan rekomendasi konten
    recommender = ContentRecommender(all_data)
    recommendation = recommender.generate_recommendation()

    # 4. Tampilkan hasil
    print("=== REKOMENDASI KONTEN BERBASIS DATA ===")
    print(f"Niche Terbaik: {recommendation['niche_terbaik']}")
    print(f"Tren Topik: {recommendation['tren_topik']}")
    print(f"Prompt Konten: {recommendation['prompt_konten']}")

if __name__ == "__main__":
    main()