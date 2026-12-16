"""Search bundled pictures in OriginChainDB. Use a separate development database."""
import sys
from originchain import Client
from model import embed_image, embed_text
from run import HOME, TABLE, read_sample


def picture(key):
    return HOME / "images" / (key + ".png")


with Client.from_env() as db:
    rows = {row["id"]: row for row in read_sample()}
    for key in rows:
        vector = embed_image(picture(key))
        db.vector.put(TABLE, key, vector, {"file": key + ".png"})

    def search(query):
        found = db.vector.search(TABLE, query, k=len(rows), metric="cosine")
        hits = [(hit.id, round(hit.score, 5)) for hit in found if hit.id in rows]
        if not hits:
            raise RuntimeError("No samples found. Check the vector index.")
        print("Ranked image matches", hits)
        return [key for key, _ in hits]

    from hashlib import sha256
    def fingerprint(key):
        return sha256(picture(key).read_bytes()).hexdigest()
    ranked = search(embed_image(picture("First")))
    print("Same bytes", [k for k in ranked if k != "First" and fingerprint(k)==fingerprint("First")])
