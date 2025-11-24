from instagrapi import Client
from dotenv import load_dotenv
import os
import pandas as pd

load_dotenv()

class InstagramScraper:
    def __init__(self):
        self.cl = Client()
        self.cl.login(os.getenv("IG_USERNAME"), os.getenv("IG_PASSWORD"))

    def get_post_metadata(self, username: str, max_posts: int = 20) -> pd.DataFrame:
        """Ambil metadata postingan dari akun publik"""
        user_id = self.cl.user_id_from_username(username)
        posts = self.cl.user_medias(user_id, amount=max_posts)
        
        data = []
        for post in posts:
            post_info = self.cl.media_info(post.id).dict()
            data.append({
                "platform": "instagram",
                "id": post.id,
                "caption": post_info["caption_text"],
                "likes": post_info["like_count"],
                "comments": post_info["comment_count"],
                "views": post_info.get("play_count", 0),  # Untuk Reel/Video
                "timestamp": post_info["taken_at"],
                "hashtags": [tag["name"] for tag in post_info["caption_hashtags"]]
            })
        return pd.DataFrame(data)