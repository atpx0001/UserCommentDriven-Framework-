"""Sample Bad North reviews. Run from collectors with Python 3.12 and Node 24."""
import json
import subprocess
from collections import Counter
from pathlib import Path

from google_play_scraper import reviews, Sort
from steamreviews.download_reviews import download_reviews_for_app_id_with_offset

out = Path("data")
out.mkdir(exist_ok=True)


def save(platform, rows):
    unique = {r["id"]: r for r in rows if r["id"] and r["text"].strip()}
    if not unique:
        raise ValueError(f"No usable reviews: {platform}")
    path = out / (platform + ".json")
    path.write_text(json.dumps(list(unique.values()), ensure_ascii=False, indent=2),
                    encoding="utf-8")
    print(platform, len(rows), len(unique), Counter(r["rating"] for r in unique.values()))


steam = []
for vote in ("negative", "positive"):
    ok, page, *_ = download_reviews_for_app_id_with_offset(
        688420, 0, chosen_request_params=dict(language="schinese", filter="recent",
                                              review_type=vote, num_per_page=100))
    if not ok or not page:
        raise RuntimeError(vote)
    for r in page:
        if r["language"] != "schinese" or r["voted_up"] != (vote == "positive"):
            raise ValueError("Steam filter mismatch")
        minutes = r["author"].get("playtime_at_review")
        if minutes is not None and minutes > 600:
            steam.append(dict(id=r["recommendationid"], rating=vote, minutes=minutes,
                              text=r["review"], date=r["timestamp_created"]))
save("steam", steam)

play = []
for stars in (2, 3):
    page, _ = reviews("com.PlausibleConcept.BadNorthFull", lang="en", country="us",
                      sort=Sort.NEWEST, count=100, filter_score_with=stars)
    if not page or any(r["score"] != stars for r in page):
        raise ValueError(f"Google Play filter failed: {stars}")
    play.extend(dict(id=r["reviewId"], rating=stars, text=r["content"],
                     date=str(r["at"]), version=r.get("reviewCreatedVersion")) for r in page)
save("play", play)

apple = []
for page in range(1, 5):
    result = subprocess.check_output(["node", "-e", """
        const store = require('app-store-scraper');
        store.reviews({id:1367121168, country:'us', sort:store.sort.RECENT,
                       page:Number(process.argv[1])})
             .then(rows => console.log(JSON.stringify(rows)))
             .catch(err => {console.error(err.message); process.exitCode=1});
    """, str(page)])
    rows = json.loads(result)
    print("App Store page", page, len(rows))
    apple.extend(dict(id=r["id"], rating=int(r["score"]), text=r["text"],
                      date=r.get("updated"), version=r.get("version"))
                 for r in rows if int(r["score"]) in (2, 3))
    if not rows:
        break
save("apple", apple)
