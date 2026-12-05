from math import isfinite


def evaluate_threshold(labels, scores, threshold):
    """Evaluate defensive classification scores against offline binary labels."""
    pairs = list(zip(labels, scores, strict=True))
    if not pairs or not isfinite(threshold):
        raise ValueError("Provide labeled scores and a finite threshold")
    tp = fp = tn = fn = 0
    for label, score in pairs:
        if label not in (0, 1) or not isfinite(score):
            raise ValueError("Expected binary labels and finite scores")
        alerted = score >= threshold
        tp += label == 1 and alerted
        fp += label == 0 and alerted
        tn += label == 0 and not alerted
        fn += label == 1 and not alerted
    return {"tp": tp, "fp": fp, "tn": tn, "fn": fn,
            "recall": tp / (tp + fn) if tp + fn else None,
            "false_positive_rate": fp / (fp + tn) if fp + tn else None}
