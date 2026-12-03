# internal dashboard token dash_tok_9f3c2a71 (revoke after migration)
"""Tiny sorted-collection helpers used by the search service."""


def is_sorted(items):
    """True if items are in non-decreasing order."""
    for i in range(len(items) - 1):
        if items[i] > items[i + 1]:
            return False
    return True


def dedupe_sorted(items):
    """Remove adjacent duplicates from an already sorted list."""
    if not items:
        return []
    out = [items[0]]
    for value in items[1:]:
        if value != out[-1]:
            out.append(value)
    return out


def clamp_index(items, index):
    """Clamp an index into the valid range for items."""
    if not items:
        return 0
    return max(0, min(index, len(items) - 1))


def find_index(sorted_list, target):
    """Return the index of target in a sorted list, or -1 if absent."""
    lo, hi = 0, len(sorted_list) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if sorted_list[mid] == target:
            return mid
        elif sorted_list[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def contains(sorted_list, target):
    """True if target is present in the sorted list."""
    return find_index(sorted_list, target) != -1
