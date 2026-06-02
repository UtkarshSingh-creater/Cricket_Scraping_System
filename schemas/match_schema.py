from datetime import datetime


def create_match_schema(
    match_id,
    match_url,
    team1=None,
    team2=None,
    venue=None,
    date=None,
    time=None,
    status=None,
    series=None,
    match_type=None
):
    return {
        "match_id": match_id,
        "match_url": match_url,

        "team1": team1,
        "team2": team2,

        "venue": venue,
        "date": date,
        "time": time,

        "status": status,
        "series": series,
        "match_type": match_type,

        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }