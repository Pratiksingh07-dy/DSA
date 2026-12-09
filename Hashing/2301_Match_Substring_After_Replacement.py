class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        from collections import defaultdict

        mapping = defaultdict(set)

        for old, new in mappings:
            mapping[old].add(new)

        m = len(sub)
        masks = {}

        for i, ch in enumerate(sub):
            bit = 1 << i

            masks[ch] = masks.get(ch, 0) | bit

            for c in mapping[ch]:
                masks[c] = masks.get(c, 0) | bit

        state = 0
        target = 1 << (m - 1)

        for ch in s:
            state = ((state << 1) | 1) & masks.get(ch, 0)

            if state & target:
                return True

        return False