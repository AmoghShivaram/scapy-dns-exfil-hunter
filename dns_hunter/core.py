import math

def subdomain_entropy(label: str) -> float:
    if not label:
        return 0.0
    counts = {c: label.count(c) for c in set(label)}
    return round(-sum((n / len(label)) * math.log2(n / len(label)) for n in counts.values()), 3)
