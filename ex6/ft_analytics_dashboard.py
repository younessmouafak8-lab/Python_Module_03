
def get_score(player: dict) -> int:
    return player["score"]


def players_data() -> list:
    data = [
        {
            "name": "alice",
            "score": 2300,
            "achievements": ["first_kill",
                             "level_10",
                             "boss_slayer",
                             "sharp_shooter", "veteran"],
            "sessions_played": 34,
            "active": True,
            "region": "north"
        },
        {
            "name": "bob",
            "score": 1700,
            "achievements": ["first_kill", "sharp_shooter", "veteran"],
            "sessions_played": 21,
            "active": True,
            "region": "east"
        },
        {
            "name": "charlie",
            "score": 2550,
            "achievements": ["first_kill",
                             "boss_slayer", "level_10",
                             "elite", "sharp_shooter",
                             "veteran", "collector"],
            "sessions_played": 40,
            "active": True,
            "region": "central"
        },
        {
            "name": "diana",
            "score": 1950,
            "achievements": ["first_kill"],
            "sessions_played": 15,
            "active": False,
            "region": "north"
        }
    ]
    return data


def get_category(score: int) -> str:
    if score > 2000:
        return "high"
    elif score >= 1800:
        return "medium"
    else:
        return "low"


def main() -> None:
    print("=== Game Analytics Dashboard ===\n")
    print("=== List Comprehension Examples ===")
    data = players_data()
    high_scores = [player['name'] for player in data if player['score'] > 2000]
    scores_doubled = [player['score']*2 for player in data]
    active_players = [player['name'] for player in data if player['active']]
    print("High scorers (>2000):", high_scores)
    print("Scores doubled:", scores_doubled)
    print("Active players:", active_players)
    print("\n=== Dict Comprehension Examples ===")
    player_scores = {player['name']: player['score'] for player in data}
    score_cat = {
        cat: sum(1 for d in data if get_category(d["score"]) == cat)
        for cat in ["high", "medium", "low"]
    }
    print("Score categories:", score_cat)
    achievements_count = {player['name']: len(player['achievements'])
                          for player in data}
    print("Player scores:", player_scores)
    print("Achievement counts:", achievements_count)
    print("\n=== Set Comprehension Examples ===")
    unique_players = {player['name'] for player in data}
    unique_achievements = {ach for player in data
                           for ach in player['achievements']}
    unique_regions = {player['region'] for player in data}
    print("Unique players:", unique_players)
    print("Unique achievements:", unique_achievements)
    print("Active regions:", unique_regions)
    print("\n=== Combined Analysis ===")
    total_players = len(data)
    total_achievements = len(unique_achievements)
    print("Total players:", total_players)
    print("Total unique achievements:", total_achievements)
    scores = [player['score'] for player in data]
    avg_score = sum(scores) / len(scores)
    print("Average score:", avg_score)
    top = max(data, key=get_score)
    print(f"Top performer: {top['name']} ({top['score']} points, "
          f"{len(top['achievements'])} achievements)")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"{e.__class__.__name__} occured: {e}")
