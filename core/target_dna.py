"""
🧬 TARGET DNA — Scores every target on 6 dimensions
Generates radar chart + recommends optimal attack vectors
"""

import plotly.graph_objects as go


DNA_DIMENSIONS = {
    "wealth": {
        "label": "💰 Wealth",
        "description": "Estimated income/assets",
        "indicators": ["homeowner", "government_job", "good_credit", "high_income", "investments"]
    },
    "gullibility": {
        "label": "🧠 Gullibility",
        "description": "How easily they believe",
        "indicators": ["trusts_authority", "responds_quickly", "emotional", "naive", "optimistic"]
    },
    "vigilance": {
        "label": "👁️ Vigilance",
        "description": "Likelihood of detecting fraud",
        "indicators": ["checks_credit", "uses_vpn", "knows_phishing", "paranoid", "cautious"]
    },
    "loneliness": {
        "label": "💔 Loneliness",
        "description": "Emotional vulnerability",
        "indicators": ["recent_breakup", "new_city", "works_alone", "no_close_friends", "online_active"]
    },
    "tech": {
        "label": "💻 Tech Literacy",
        "description": "Ability to spot digital fraud",
        "indicators": ["uses_2fa", "knows_https", "downloads_apps", "uses_password_manager", "tech_job"]
    },
    "urgency": {
        "label": "⚡ Urgency",
        "description": "Panic response under pressure",
        "indicators": ["acts_fast", "panics_easily", "avoids_conflict", "wants_pleasure", "impulsive"]
    }
}


def score_target(answers: dict) -> dict:
    """
    Score a target based on observed answers/observations.
    answers = {"wealth": 7, "gullibility": 5, "vigilance": 3, ...}
    Returns scores + attack vector recommendations.
    """
    scores = {}
    for dim in DNA_DIMENSIONS:
        scores[dim] = max(1, min(10, int(answers.get(dim, 5))))

    # Recommend optimal attack vectors based on DNA
    vectors = []

    if scores["loneliness"] >= 7:
        vectors.append("💌 ROMANCE/CONNECTION — target their emotional void")
    if scores["gullibility"] >= 7:
        vectors.append("🎣 AUTHORITY IMPERSONATION — they trust officials")
    if scores["urgency"] >= 7:
        vectors.append("⏰ PRESSURE PLAY — 'act now or lose everything'")
    if scores["wealth"] >= 7 and scores["vigilance"] <= 4:
        vectors.append("💰 HIGH-YIELD BUST-OUT — rich + careless = jackpot")
    if scores["tech"] <= 3:
        vectors.append("💻 PHISHING PAGES — they can't spot fakes")
    if scores["vigilance"] >= 7:
        vectors.append("🐌 SLOW CON — they detect fast plays, so go slow")
    if scores["loneliness"] >= 7 and scores["gullibility"] >= 7:
        vectors.append("💍 PIG BUTCHERING — loneliness + gullibility = perfect romance scam")

    return {
        "scores": scores,
        "attack_vectors": vectors,
        "overall_difficulty": round(sum(scores.values()) / 6, 1),
        "verdict": _get_verdict(scores)
    }


def generate_radar_chart(scores: dict) -> go.Figure:
    """Generate a radar/spider chart of target DNA."""
    categories = list(DNA_DIMENSIONS.values())
    labels = [c["label"] for c in categories]
    values = [scores.get(dim, 5) for dim in DNA_DIMENSIONS]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=values,
        theta=labels,
        fill="toself",
        name="Target DNA",
        line=dict(color="#e94560", width=2),
        fillcolor="rgba(233,69,96,0.2)"
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 10])),
        showlegend=False,
        title="🧬 TARGET DNA PROFILE",
        height=400,
        margin=dict(l=60, r=60, t=60, b=60)
    )
    return fig


def _get_verdict(scores: dict) -> str:
    avg = sum(scores.values()) / 6
    if avg >= 7:
        return "🏆 EASY TARGET — high yield, low effort. Go aggressive."
    elif avg >= 5:
        return "🎯 STANDARD TARGET — moderate effort. Use tailored approach."
    elif avg >= 3:
        return "🧠 CHALLENGING TARGET — careful planning needed. Slow con recommended."
    else:
        return "💀 HARD TARGET — may need weeks/months. Patience is mandatory."
