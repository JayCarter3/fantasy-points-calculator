player = {
    "name": "Bijan Robinson",
    "rush_yds": 104,
    "rush_td": 1,
    "receptions": 5,
    "rec_yds": 38,
    "rec_td": 0,
    "fumbles_lost": 1,
}

rules = {
    "rush_yds": 0.1,
    "rush_td": 6,
    "receptions": 0,
    "rec_yds": 0.1,
    "rec_td": 6,
    "fumbles_lost": -2
}

points = 0
for stat in rules:
    points += player[stat] * rules[stat]

print(player["name"], "scored", round(points, 2), "points")