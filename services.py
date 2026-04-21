from collections import defaultdict


def filter_bowler_events(events, bowler_id):
    return [e for e in events if e.bowler_id == bowler_id]


def calculate_basic_metrics(events):
    balls = sum(1 for e in events if e.is_legal_delivery)
    runs = sum(e.runs_off_bat + e.extras for e in events)
    wickets = sum(1 for e in events if e.is_wicket)

    dot_balls = sum(
        1 for e in events
        if e.is_legal_delivery and (e.runs_off_bat + e.extras) == 0
    )

    economy = (runs / balls * 6) if balls else 0
    dot_percentage = (dot_balls / balls * 100) if balls else 0

    return {
        "balls": balls,
        "runs": runs,
        "wickets": wickets,
        "dot_balls": dot_balls,
        "economy": round(economy, 2),
        "dot_percentage": round(dot_percentage, 2)
    }


def analyze_recent_overs(events):
    over_map = defaultdict(list)

    for e in events:
        over_map[e.over_number].append(e)

    sorted_overs = sorted(over_map.keys())
    recent_overs = sorted_overs[-3:]  # last 3 overs

    trend_score = 0
    over_summaries = []

    for over in recent_overs:
        over_events = over_map[over]
        runs = sum(e.runs_off_bat + e.extras for e in over_events)
        wickets = sum(1 for e in over_events if e.is_wicket)

        over_summaries.append({
            "over": over,
            "runs": runs,
            "wickets": wickets
        })

        if runs <= 6:
            trend_score += 2
        elif runs <= 10:
            trend_score += 1
        else:
            trend_score -= 1

        trend_score += wickets * 3

    return trend_score, over_summaries


def compute_form_score(metrics, trend_score):
    """
    Explainable scoring:
    - Wickets → strong positive
    - Economy → negative if high
    - Dot % → pressure indicator
    - Recent trend → momentum
    """
    score = (
        metrics["wickets"] * 20
        - metrics["economy"] * 2
        + metrics["dot_percentage"] * 0.5
        + trend_score
    )
    return round(score, 2)


def classify_form(score):
    if score >= 60:
        return "Excellent"
    elif score >= 40:
        return "Good"
    elif score >= 20:
        return "Average"
    else:
        return "Poor"


def generate_bowling_form(payload):
    bowler_id = payload.bowler_id
    events = payload.events

    bowler_events = filter_bowler_events(events, bowler_id)

    if not bowler_events:
        return {
            "bowler_id": bowler_id,
            "message": "No data available for this bowler"
        }

    metrics = calculate_basic_metrics(bowler_events)
    trend_score, recent_overs = analyze_recent_overs(bowler_events)

    form_score = compute_form_score(metrics, trend_score)
    form_label = classify_form(form_score)

    return {
        "bowler_id": bowler_id,
        "form_score": form_score,
        "form_label": form_label,
        "metrics": metrics,
        "recent_overs": recent_overs,
        "trend_score": trend_score
    }