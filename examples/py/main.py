import random

import requests  # pip install requests

print(
    random.choice(
        requests.get("https://meme-database.robonamari.ir/database.json").json()[
            "links"
        ]
    )
)
