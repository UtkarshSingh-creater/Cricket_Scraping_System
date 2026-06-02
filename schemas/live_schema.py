from datetime import datetime


def create_live_schema(
    match_id,
    match_url,
    score=None,
    overs=None,
    current_batsmen=None,
    current_bowler=None,
    partnership=None,
    last_wicket=None
):
    return {
        "match_id": match_id,
        "match_url": match_url,

        "score": score,
        "overs": overs,

        "current_batsmen": current_batsmen or [],
        "current_bowler": current_bowler or {},

        "partnership": partnership,
        "last_wicket": last_wicket,

        "updated_at": datetime.utcnow()
    }