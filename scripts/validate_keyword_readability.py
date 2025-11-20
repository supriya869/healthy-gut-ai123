# scripts/validate_keyword_readability.py
import sys, re, json
try:
    from textstat import flesch_kincaid_grade
except Exception:
    print("Install dependency: pip install textstat")
    sys.exit(1)

def keyword_density(text, keyword):
    words = re.findall(r"\w+", text.lower())
    total = len(words)
    occ = sum(1 for w in words if w == keyword.lower())
    density = (occ / total) * 100 if total>0 else 0
    return total, occ, density

def first_100_words(text):
    words = re.findall(r"\w+|\S", text)
    return " ".join(words[:100])

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python validate_keyword_readability.py <article_file.md> \"primary keyword\"")
        sys.exit(1)
    file_path = sys.argv[1]
    keyword = sys.argv[2]
    text = open(file_path, "r", encoding="utf-8").read()
    total, occ, density = keyword_density(text, keyword)
    fk = flesch_kincaid_grade(text)
    first100 = first_100_words(text)
    results = {
        "words": total,
        "occurrences": occ,
        "density_percent": round(density, 4),
        "fk_grade": round(fk, 2),
        "first_100_words": first100
    }
    print(json.dumps(results, indent=2))
