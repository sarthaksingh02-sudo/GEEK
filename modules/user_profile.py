import datetime
from modules.memory import store_memory, search_memory

PROFILE_TAG = "USER_PROFILE"


def create_user_profile(
    user_id,
    risk_tolerance,
    preferred_kpis,
    preferred_sectors,
    preferred_geographies,
    investment_horizon,
):

    profile = {
        "type": PROFILE_TAG,
        "user_id": user_id,
        "risk_tolerance": risk_tolerance,
        "preferred_kpis": preferred_kpis,
        "preferred_sectors": preferred_sectors,
        "preferred_geographies": preferred_geographies,
        "investment_horizon": investment_horizon,
        "last_updated": str(datetime.datetime.now()),
    }

    store_memory(f"User profile for {user_id}", profile)
    return profile


def load_user_profile(user_id):

    results = search_memory(f"User profile for {user_id}")

    for r in results:
        payload = r.payload
        if payload.get("type") == PROFILE_TAG:
            return payload

    return None