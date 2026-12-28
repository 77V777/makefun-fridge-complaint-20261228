import os
TEXT = 'You open me at midnight, stare for a full minute like the leftovers might rearrange themselves into a personality, then close me and order takeout — I keep your secrets cold, the least you could do is throw out the sauce from March.'
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
dest = os.path.join(out_dir, "entry.txt")
with open(dest, "w", encoding="utf-8") as fh:
    fh.write(TEXT)
os.chmod(dest, 0o644)
