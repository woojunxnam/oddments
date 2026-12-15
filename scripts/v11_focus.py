"""Select intact sentences for inline emphasis without rewriting the lesson."""
import re


def select_focus(section, contrast=None):
    sentences = []
    for paragraph in (section['intro'], section['detail']):
        for fragment in re.split(r'(?<=[?!])\s+|(?<!\b[A-Z]\.)(?<!\bNo\.)(?<!\bDr\.)(?<=\.)\s+(?=[A-Z0-9])', paragraph):
            sentence = fragment.strip()
            if sentence:
                sentences.append(sentence)
    if contrast:
        cue = contrast['focus'].casefold()
        return next(s for s in sentences if cue in s.casefold())

    def importance(text):
        score = 0
        for pattern, weight in (
            (r'\b(must|shall|may only|requires?|required|cannot|prohibited|permitted|may not)\b', 5),
            (r'\b(if|only|unless|except|before|after|without|whenever|until|when)\b', 3),
            (r'\b(within|no later|at least|more than|at most|up to|less than|no more)\b', 4),
            (r'\b(hours?|days?|minutes?|years?|months?|weeks?|percent|doses?|tablets?|mg|ml)\b', 2),
            (r'\d', 1),
            (r'\b(do not|does not|never|instead|not enough|may also)\b', 2),
            (r'^(For example|Suppose|Imagine|A patient|This |It |That |Those |These |They )', -4),
        ):
            if re.search(pattern, text, re.I):
                score += weight
        if len(text) < 38 or len(text) > 230:
            score -= 4
        return score
    return max(sentences, key=importance)
