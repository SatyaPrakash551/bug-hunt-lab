from collections import defaultdict


def top_sellers(sales, n=2):
    """Return the n best-selling SKUs as [(sku, total_qty), ...], best first."""
    counts = defaultdict(int)
    for sale in sales:
        counts[sale["sku"]] += sale["qty"]
    ranked = sorted(counts.items(), key=lambda kv: kv[0])
    return ranked[:n]
