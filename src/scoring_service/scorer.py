from .schemas import CustomerTier, PriorityLevel, TicketRequest, TicketScore

URGENT_KEYWORDS = [
    "down", "outage", "breach", "hack", "error", "broken",
    "critical", "urgent", "emergency", "not working", "can't login",
    "data loss", "corrupted"
]

TIER_BASE_SCORE = {
    CustomerTier.FREE: 0.2,
    CustomerTier.PRO: 0.4,
    CustomerTier.ENTERPRISE: 0.6,
}


def score_ticket(request: TicketRequest) -> TicketScore:
    score = TIER_BASE_SCORE[request.customer_tier]
    matched_keywords = []

    combined_text = f"{request.subject} {request.message}".lower()
    for keyword in URGENT_KEYWORDS:
        if keyword in combined_text:
            score += 0.1
            matched_keywords.append(keyword)

    score = min(score, 1.0)

    if score >= 0.8:
        level = PriorityLevel.CRITICAL
    elif score >= 0.6:
        level = PriorityLevel.HIGH
    elif score >= 0.4:
        level = PriorityLevel.MEDIUM
    else:
        level = PriorityLevel.LOW

    if matched_keywords:
        reasoning = f"Tier: {request.customer_tier.value}. Urgent keywords found: {', '.join(matched_keywords)}."
    else:
        reasoning = f"Tier: {request.customer_tier.value}. No urgent keywords detected."

    return TicketScore(
        ticket_id=request.ticket_id,
        priority_level=level,
        score=round(score, 2),
        reasoning=reasoning,
    )