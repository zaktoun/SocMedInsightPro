socmedinsight_pro/
├── core/                  # Modul inti fungsionalitas
│   ├── platform_scrapers/ # Scraping/data retrieval per platform
│   │   ├── instagram.py
│   │   ├── facebook.py
│   │   ├── tiktok.py
│   │   ├── linkedin.py
│   │   ├── youtube.py
│   │   └── thread.py
│   ├── analyzers/         # Modul analisis berbagai aspek
│   │   ├── trend_analyzer.py
│   │   ├── hook_analyzer.py
│   │   ├── niche_analyzer.py
│   │   ├── leads_analyzer.py
│   │   ├── storytelling_analyzer.py
│   │   ├── seo_analyzer.py
│   │   └── prompt_generator.py
│   ├── data_manager.py    # Pengelolaan data (simpan, muat)
│   └── recommender.py     # Modul rekomendasi konten
├── examples/              # Contoh penggunaan
│   └── run_analysis.py
├── requirements.txt       # Daftar library yang dibutuhkan
└── README.md