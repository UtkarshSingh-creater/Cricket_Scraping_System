from rest_framework.decorators import api_view
from rest_framework.response import Response

from database.mongodb import (
    matches_collection,
    live_collection,
    scorecard_collection,
    squads_collection
)


@api_view(["GET"])
def matches_list(request):

    data=list(
        matches_collection.find(
            {},
            {"_id": 0}
        )
    )

    return Response(data)


@api_view(["GET"])
def live_scores(request):

    data=list(
        live_collection.find(
            {},
            {"_id": 0}
        )
    )

    return Response(data)


@api_view(["GET"])
def scorecards(request):

    data=list(
        scorecard_collection.find(
            {},
            {"_id": 0}
        )
    )

    return Response(data)


@api_view(["GET"])
def squads(request):

    data = list(
        squads_collection.find(
            {},
            {"_id": 0}
        )
    )

    return Response(data)