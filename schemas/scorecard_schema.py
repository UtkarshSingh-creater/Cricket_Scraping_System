from datetime import datetime


def create_scorecard_schema(
    match_id,
    match_url,
    batting=None,
    bowling=None,
    fall_of_wickets=None,
    partnerships=None,
    extras=None
):
    return {
        "match_id": match_id,
        "match_url": match_url,

        "batting": batting or [],
        "bowling": bowling or [],

        "fall_of_wickets": fall_of_wickets or [],
        "partnerships": partnerships or [],

        "extras": extras or {},

        "updated_at": datetime.utcnow()
    }