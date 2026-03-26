"""
Sample News Articles Dataset
==============================
A small, realistic dataset of 30 news articles across 6 categories.
This is used to demonstrate the semantic search engine.

In a real project you could replace this with:
  - A CSV / JSON file of scraped news
  - The NewsAPI (https://newsapi.org/) for live headlines
  - Any dataset from Hugging Face (e.g. "cc_news")
"""

SAMPLE_ARTICLES = [
    # ── Technology ────────────────────────────────────────────────────────────
    {
        "id": "tech_001",
        "title": "OpenAI Releases GPT-5 with Advanced Reasoning Capabilities",
        "content": (
            "OpenAI has unveiled GPT-5, claiming it surpasses human-level "
            "performance on a broad set of professional benchmarks. The model "
            "features a new chain-of-thought architecture that allows it to "
            "decompose complex problems before answering."
        ),
        "category": "technology",
        "source": "TechCrunch",
        "url": "https://techcrunch.com/sample/gpt5",
    },
    {
        "id": "tech_002",
        "title": "Google DeepMind Achieves Breakthrough in Protein Folding",
        "content": (
            "Researchers at Google DeepMind have extended AlphaFold to predict "
            "protein-ligand interactions with atomic precision, potentially "
            "accelerating drug discovery by a decade."
        ),
        "category": "technology",
        "source": "Nature",
        "url": "https://nature.com/sample/deepmind",
    },
    {
        "id": "tech_003",
        "title": "Meta Announces Open-Source Llama 4 Language Model",
        "content": (
            "Meta AI has released Llama 4 under an open-source licence. "
            "With 400 billion parameters, it matches proprietary models on "
            "coding and mathematics while remaining freely downloadable."
        ),
        "category": "technology",
        "source": "The Verge",
        "url": "https://theverge.com/sample/llama4",
    },
    {
        "id": "tech_004",
        "title": "Apple Vision Pro 2 Brings Spatial Computing to Mainstream",
        "content": (
            "Apple's second-generation mixed-reality headset weighs 30% less "
            "and costs $1,999 — half the price of the original. Analysts "
            "predict 5 million units sold in the first year."
        ),
        "category": "technology",
        "source": "Bloomberg",
        "url": "https://bloomberg.com/sample/visionpro2",
    },
    {
        "id": "tech_005",
        "title": "Quantum Computing Startup Achieves 1000-Qubit Milestone",
        "content": (
            "IonQ has demonstrated a 1000-qubit trapped-ion processor, marking "
            "a key step towards fault-tolerant quantum computing. The chip ran "
            "a molecular simulation that would take classical supercomputers "
            "millions of years."
        ),
        "category": "technology",
        "source": "Wired",
        "url": "https://wired.com/sample/quantum",
    },

    # ── Climate & Environment ─────────────────────────────────────────────────
    {
        "id": "env_001",
        "title": "Solar Power Breaks Global Record, Now Cheapest Energy Ever",
        "content": (
            "The International Energy Agency reports that solar photovoltaic "
            "energy now costs just $20 per megawatt-hour in sun-rich regions, "
            "making it the least expensive electricity source in history."
        ),
        "category": "environment",
        "source": "IEA",
        "url": "https://iea.org/sample/solar",
    },
    {
        "id": "env_002",
        "title": "Amazon Rainforest Deforestation Drops 50% in Two Years",
        "content": (
            "Satellite data shows Brazil reduced Amazon deforestation by half "
            "compared with 2022 peaks, driven by stricter enforcement and "
            "international pressure ahead of COP31."
        ),
        "category": "environment",
        "source": "Reuters",
        "url": "https://reuters.com/sample/amazon",
    },
    {
        "id": "env_003",
        "title": "Arctic Sea Ice Reaches Lowest Recorded Summer Extent",
        "content": (
            "Scientists report Arctic sea ice shrunk to 3.1 million square "
            "kilometres this August — the lowest on record — raising concerns "
            "about ocean circulation and global weather patterns."
        ),
        "category": "environment",
        "source": "NSIDC",
        "url": "https://nsidc.org/sample/arctic",
    },
    {
        "id": "env_004",
        "title": "Wind Farm Off Scotland Coast to Power 2 Million Homes",
        "content": (
            "The Moray West offshore wind project, comprising 60 turbines each "
            "15MW, has gone live in the North Sea. It will supply renewable "
            "electricity to around two million Scottish households."
        ),
        "category": "environment",
        "source": "BBC",
        "url": "https://bbc.com/sample/moray",
    },
    {
        "id": "env_005",
        "title": "Electric Vehicles Surpass 20% of New Car Sales Globally",
        "content": (
            "For the first time, electric vehicles accounted for more than one "
            "in five new cars sold worldwide in 2025, with China leading at "
            "45% EV market share, according to BloombergNEF."
        ),
        "category": "environment",
        "source": "BloombergNEF",
        "url": "https://bloomberg.com/sample/ev",
    },

    # ── Health & Medicine ─────────────────────────────────────────────────────
    {
        "id": "health_001",
        "title": "mRNA Cancer Vaccine Shows 90% Tumour Reduction in Trials",
        "content": (
            "BioNTech's personalised mRNA cancer vaccine, combined with "
            "pembrolizumab, reduced tumour size by 90% in melanoma patients "
            "during Phase III trials, according to results published in NEJM."
        ),
        "category": "health",
        "source": "NEJM",
        "url": "https://nejm.org/sample/mrna-vaccine",
    },
    {
        "id": "health_002",
        "title": "WHO Declares End of COVID-19 Public Health Emergency",
        "content": (
            "The World Health Organisation has formally ended the COVID-19 "
            "international public health emergency, shifting to long-term "
            "management similar to seasonal flu monitoring."
        ),
        "category": "health",
        "source": "WHO",
        "url": "https://who.int/sample/covid",
    },
    {
        "id": "health_003",
        "title": "Ozempic Shown to Reduce Heart Attack Risk by 20%",
        "content": (
            "A large cardiovascular outcomes trial found that semaglutide "
            "(Ozempic/Wegovy) reduces major adverse cardiac events by 20% in "
            "non-diabetic obese patients, expanding its clinical applications."
        ),
        "category": "health",
        "source": "Lancet",
        "url": "https://thelancet.com/sample/semaglutide",
    },
    {
        "id": "health_004",
        "title": "CRISPR Gene Therapy Cures Sickle Cell Disease in 50 Patients",
        "content": (
            "A multi-centre trial using Casgevy, the first approved CRISPR "
            "therapy, has cured sickle cell disease in all 50 enrolled "
            "patients with no serious adverse events after two years of "
            "follow-up."
        ),
        "category": "health",
        "source": "Science",
        "url": "https://science.org/sample/crispr",
    },
    {
        "id": "health_005",
        "title": "Regular Exercise Cuts Dementia Risk by 35%, Study Finds",
        "content": (
            "A 20-year longitudinal study of 350,000 adults found that "
            "150 minutes of moderate aerobic exercise per week is associated "
            "with a 35% lower risk of developing dementia, reinforcing "
            "physical activity as a key preventive measure."
        ),
        "category": "health",
        "source": "JAMA",
        "url": "https://jamanetwork.com/sample/exercise",
    },

    # ── Finance & Economy ─────────────────────────────────────────────────────
    {
        "id": "finance_001",
        "title": "US Federal Reserve Cuts Interest Rates to 4.25%",
        "content": (
            "The Federal Reserve cut its benchmark interest rate by 25 basis "
            "points to 4.25%, citing cooling inflation and a softening labour "
            "market. Markets rallied on the news."
        ),
        "category": "finance",
        "source": "WSJ",
        "url": "https://wsj.com/sample/fed-cut",
    },
    {
        "id": "finance_002",
        "title": "Bitcoin Crosses $200,000 Amid Institutional Adoption Wave",
        "content": (
            "Bitcoin surpassed $200,000 for the first time after BlackRock "
            "and Fidelity spot ETFs recorded combined inflows of $5 billion "
            "in a single week, cementing crypto's place in institutional "
            "portfolios."
        ),
        "category": "finance",
        "source": "CoinDesk",
        "url": "https://coindesk.com/sample/bitcoin",
    },
    {
        "id": "finance_003",
        "title": "India Overtakes Japan as World's Fourth-Largest Economy",
        "content": (
            "The IMF confirmed India's GDP reached $4.9 trillion in 2025, "
            "surpassing Japan and making it the fourth-largest economy globally, "
            "driven by services exports and manufacturing growth."
        ),
        "category": "finance",
        "source": "IMF",
        "url": "https://imf.org/sample/india",
    },
    {
        "id": "finance_004",
        "title": "Nvidia Market Cap Hits $5 Trillion on AI Chip Demand",
        "content": (
            "Nvidia became the first semiconductor company to reach a $5 "
            "trillion market capitalisation, fuelled by relentless demand for "
            "its H100 and Blackwell GPUs from cloud providers and AI labs."
        ),
        "category": "finance",
        "source": "FT",
        "url": "https://ft.com/sample/nvidia",
    },
    {
        "id": "finance_005",
        "title": "Global Inflation Falls Below 3% for First Time Since 2020",
        "content": (
            "The IMF's latest World Economic Outlook reports global headline "
            "inflation has fallen to 2.8%, below the 3% threshold for the "
            "first time since the pandemic, easing pressure on central banks."
        ),
        "category": "finance",
        "source": "IMF",
        "url": "https://imf.org/sample/inflation",
    },

    # ── Sports ────────────────────────────────────────────────────────────────
    {
        "id": "sports_001",
        "title": "India Win Cricket World Cup Final Against Australia",
        "content": (
            "India lifted the ICC Cricket World Cup after a thrilling final "
            "in Ahmedabad, defeating Australia by 6 wickets. Virat Kohli "
            "was named Player of the Tournament for his 600-run campaign."
        ),
        "category": "sports",
        "source": "ESPN Cricinfo",
        "url": "https://espncricinfo.com/sample/cwc",
    },
    {
        "id": "sports_002",
        "title": "Carlos Alcaraz Wins Fourth Grand Slam at Australian Open",
        "content": (
            "Carlos Alcaraz claimed his fourth Grand Slam title at the "
            "Australian Open, defeating Jannik Sinner in a five-set thriller. "
            "At 22, he is the youngest player to win four slams."
        ),
        "category": "sports",
        "source": "ATP",
        "url": "https://atptour.com/sample/alcaraz",
    },
    {
        "id": "sports_003",
        "title": "Real Madrid Clinches Champions League Title in Paris Final",
        "content": (
            "Real Madrid defeated Manchester City 2-1 in the Champions League "
            "final at the Stade de France, claiming a record 16th European "
            "title. Kylian Mbappé scored both goals."
        ),
        "category": "sports",
        "source": "UEFA",
        "url": "https://uefa.com/sample/ucl",
    },
    {
        "id": "sports_004",
        "title": "Armand Duplantis Sets New Pole Vault World Record at 6.27m",
        "content": (
            "Swedish pole vaulter Armand Duplantis cleared 6.27 metres at the "
            "Diamond League final in Zurich, extending his own world record "
            "for the ninth time in his career."
        ),
        "category": "sports",
        "source": "World Athletics",
        "url": "https://worldathletics.org/sample/duplantis",
    },
    {
        "id": "sports_005",
        "title": "Paris 2024 Olympics: USA Tops Medal Table with 40 Golds",
        "content": (
            "The United States finished atop the Paris 2024 Olympic medal "
            "table with 40 gold medals, followed by China and Great Britain. "
            "The Games set an attendance record with 9.6 million tickets sold."
        ),
        "category": "sports",
        "source": "IOC",
        "url": "https://olympics.com/sample/paris2024",
    },

    # ── Politics & World Affairs ───────────────────────────────────────────────
    {
        "id": "politics_001",
        "title": "EU Passes Landmark AI Regulation Act",
        "content": (
            "The European Union's Artificial Intelligence Act has entered into "
            "force, imposing strict risk-based rules on high-risk AI systems "
            "including facial recognition, hiring tools, and credit scoring."
        ),
        "category": "politics",
        "source": "Politico",
        "url": "https://politico.eu/sample/ai-act",
    },
    {
        "id": "politics_002",
        "title": "G20 Summit Agrees to 2% Global Billionaire Tax",
        "content": (
            "G20 leaders, meeting in Johannesburg, reached a historic agreement "
            "on a 2% minimum effective tax on billionaires' wealth, expected "
            "to raise $250 billion annually for climate and development funds."
        ),
        "category": "politics",
        "source": "Guardian",
        "url": "https://theguardian.com/sample/g20-tax",
    },
    {
        "id": "politics_003",
        "title": "Ukraine-Russia Ceasefire Negotiations Resume in Geneva",
        "content": (
            "Delegations from Ukraine and Russia have arrived in Geneva for "
            "the first direct peace talks in over two years, mediated by the "
            "United Nations and Switzerland."
        ),
        "category": "politics",
        "source": "Reuters",
        "url": "https://reuters.com/sample/ukraine-talks",
    },
    {
        "id": "politics_004",
        "title": "Taiwan Presidential Election: DPP Wins Third Consecutive Term",
        "content": (
            "Taiwan's Democratic Progressive Party secured a third consecutive "
            "presidential term, signalling the island's continued commitment "
            "to its democratic identity amid ongoing tensions with China."
        ),
        "category": "politics",
        "source": "BBC",
        "url": "https://bbc.com/sample/taiwan",
    },
    {
        "id": "politics_005",
        "title": "UN Security Council Adopts Resolution on Gaza Humanitarian Aid",
        "content": (
            "The UN Security Council unanimously adopted a resolution demanding "
            "unimpeded humanitarian access in Gaza, calling for at least 500 "
            "aid trucks per day and protection of medical facilities."
        ),
        "category": "politics",
        "source": "UN News",
        "url": "https://news.un.org/sample/gaza",
    },
]
