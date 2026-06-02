from datetime import datetime


def create_squad_schema(
    match_id,
    match_url,
    team1,
    team2,
    team1_playing_xi=None,
    team2_playing_xi=None,
    team1_bench=None,
    team2_bench=None
):
    return {
        "match_id": match_id,
        "match_url": match_url,

        "team1": team1,
        "team2": team2,

        "team1_playing_xi": team1_playing_xi or [],
        "team2_playing_xi": team2_playing_xi or [],

        "team1_bench": team1_bench or [],
        "team2_bench": team2_bench or [],

        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }