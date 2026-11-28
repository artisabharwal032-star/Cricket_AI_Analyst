import os
import time
import numpy as np
import pandas as pd
import requests

print("🚀 Fixing Real Player-Team Mappings & Generating Extended Dataset...")

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

np.random.seed(42)

# 1. Real World Explicit Player-Team Mapping
real_players = [
    # India
    {"name": "Virat Kohli", "team": "India", "role": "BAT"},
    {"name": "Rohit Sharma", "team": "India", "role": "BAT"},
    {"name": "Jasprit Bumrah", "team": "India", "role": "BOWL"},
    {"name": "Shubman Gill", "team": "India", "role": "BAT"},
    {"name": "Suryakumar Yadav", "team": "India", "role": "BAT"},
    {"name": "Hardik Pandya", "team": "India", "role": "AR"},
    {"name": "Ravindra Jadeja", "team": "India", "role": "AR"},
    {"name": "Rishabh Pant", "team": "India", "role": "WK"},
    {"name": "Kuldeep Yadav", "team": "India", "role": "BOWL"},
    {"name": "Yashasvi Jaiswal", "team": "India", "role": "BAT"},
    {"name": "Rinku Singh", "team": "India", "role": "BAT"},
    {"name": "Mohammed Shami", "team": "India", "role": "BOWL"},
    
    # Australia
    {"name": "Steve Smith", "team": "Australia", "role": "BAT"},
    {"name": "Pat Cummins", "team": "Australia", "role": "AR"},
    {"name": "Mitchell Starc", "team": "Australia", "role": "BOWL"},
    {"name": "Travis Head", "team": "Australia", "role": "BAT"},
    {"name": "Glenn Maxwell", "team": "Australia", "role": "AR"},
    {"name": "Adam Zampa", "team": "Australia", "role": "BOWL"},
    
    # England
    {"name": "Jos Buttler", "team": "England", "role": "WK"},
    {"name": "Ben Stokes", "team": "England", "role": "AR"},
    {"name": "Phil Salt", "team": "England", "role": "BAT"},
    {"name": "Jofra Archer", "team": "England", "role": "BOWL"},
    
    # South Africa
    {"name": "Kagiso Rabada", "team": "South Africa", "role": "BOWL"},
    {"name": "Heinrich Klaasen", "team": "South Africa", "role": "WK"},
    {"name": "David Miller", "team": "South Africa", "role": "BAT"},
    {"name": "Anrich Nortje", "team": "South Africa", "role": "BOWL"},
    
    # Other Elite Players
    {"name": "Rashid Khan", "team": "Afghanistan", "role": "AR"},
    {"name": "Nicholas Pooran", "team": "West Indies", "role": "WK"},
    {"name": "Andre Russell", "team": "West Indies", "role": "AR"},
    {"name": "Sunil Narine", "team": "West Indies", "role": "AR"}
]

venues_data = [
    {"venue": "Wankhede Stadium", "city": "Mumbai", "lat": 18.9389, "lon": 72.8258},
    {"venue": "M Chinnaswamy Stadium", "city": "Bengaluru", "lat": 12.9788, "lon": 77.5997},
    {"venue": "Narendra Modi Stadium", "city": "Ahmedabad", "lat": 23.0917, "lon": 72.5975},
    {"venue": "MA Chidambaram Stadium", "city": "Chennai", "lat": 13.0628, "lon": 80.2796},
    {"venue": "Eden Gardens", "city": "Kolkata", "lat": 22.5646, "lon": 88.3433},
    {"venue": "Sydney Cricket Ground", "city": "Sydney", "lat": -33.8920, "lon": 151.2247},
    {"venue": "Melbourne Cricket Ground", "city": "Melbourne", "lat": -37.8199, "lon": 144.9834}
]

players_list = []
teams = ["India", "Australia", "England", "South Africa", "New Zealand", "Pakistan", "West Indies", "Sri Lanka"]
roles = ["BAT", "BOWL", "AR", "WK"]

# Process Real Players First
for i, rp in enumerate(real_players):
    pid = f"P{i+1:03d}"
    venue_obj = np.random.choice(venues_data)
    players_list.append({
        "player_id": pid,
        "name": rp["name"],
        "team": rp["team"],
        "role": rp["role"],
        "age": np.random.randint(24, 38),
        "nationality": rp["team"],
        "stadium": venue_obj["venue"]
    })

# Add Generic Domestic / International Squad Members (Up to 200)
for i in range(len(real_players) + 1, 201):
    pid = f"P{i:03d}"
    t = teams[i % len(teams)]
    p_name = f"Player_{t}_{i}"
    r = np.random.choice(roles)
    v_obj = np.random.choice(venues_data)
    players_list.append({
        "player_id": pid,
        "name": p_name,
        "team": t,
        "role": r,
        "age": np.random.randint(20, 35),
        "nationality": t,
        "stadium": v_obj["venue"]
    })

df_players = pd.DataFrame(players_list)

# 2. Batting & Bowling Statistics Generator
batting_records = []
bowling_records = []

for p in players_list:
    pid = p["player_id"]
    role = p["role"]
    matches = np.random.randint(30, 150)
    
    if role in ["BAT", "WK"]:
        runs = np.random.randint(1200, 5000)
        innings = int(matches * np.random.uniform(0.85, 0.98))
        avg = round(runs / max(1, (innings - np.random.randint(5, 20))), 2)
        sr = round(np.random.uniform(130.0, 168.0), 2)
    elif role == "AR":
        runs = np.random.randint(500, 2500)
        innings = int(matches * np.random.uniform(0.60, 0.80))
        avg = round(runs / max(1, (innings - np.random.randint(3, 10))), 2)
        sr = round(np.random.uniform(135.0, 175.0), 2)
    else:
        runs = np.random.randint(30, 400)
        innings = int(matches * np.random.uniform(0.20, 0.45))
        avg = round(runs / max(1, (innings - np.random.randint(1, 5))), 2)
        sr = round(np.random.uniform(80.0, 115.0), 2)
        
    batting_records.append({
        "player_id": pid,
        "matches": matches,
        "innings": innings,
        "runs": runs,
        "average": avg,
        "strike_rate": sr,
        "fifties": int(runs // 250),
        "hundreds": int(runs // 900) if role in ["BAT", "WK"] else 0,
        "highest_score": np.random.randint(85, 140) if role in ["BAT", "WK"] else np.random.randint(30, 75),
        "fours": int(runs * 0.09),
        "sixes": int(runs * 0.035)
    })
    
    if role in ["BOWL", "AR"]:
        overs = round(matches * np.random.uniform(3.2, 3.9), 1)
        wkts = int(overs * np.random.uniform(0.35, 0.70))
        econ = round(np.random.uniform(6.4, 9.1), 2)
        runs_conc = int(overs * econ)
        bowling_records.append({
            "player_id": pid,
            "matches": matches,
            "overs": overs,
            "runs_conceded": runs_conc,
            "wickets": wkts,
            "economy": econ,
            "best_bowling": f"{np.random.randint(3, 6)}/{np.random.randint(12, 35)}"
        })

df_batting = pd.DataFrame(batting_records)
df_bowling = pd.DataFrame(bowling_records)

# 3. Matches History (500 Matches)
matches_list = []
dates = pd.date_range(start="2023-01-01", end="2026-08-01", periods=500)

for i in range(500):
    t1, t2 = np.random.choice(teams, size=2, replace=False)
    v = np.random.choice([vd["venue"] for vd in venues_data])
    winner = np.random.choice([t1, t2])
    score1 = f"{np.random.randint(150, 230)}/{np.random.randint(3, 9)}"
    score2 = f"{np.random.randint(135, 225)}/{np.random.randint(4, 10)}"
    
    matches_list.append({
        "match_id": f"M{1000 + i}",
        "date": dates[i].strftime("%Y-%m-%d"),
        "team1": t1,
        "team2": t2,
        "venue": v,
        "winner": winner,
        "score": f"{score1} vs {score2}"
    })

df_matches = pd.DataFrame(matches_list)

# 4. Live Weather Fetch
weather_records = []
for vd in venues_data:
    try:
        w_url = f"https://api.open-meteo.com/v1/forecast?latitude={vd['lat']}&longitude={vd['lon']}&current=temperature_2m,relative_humidity_2m,rain,wind_speed_10m"
        w_res = requests.get(w_url, timeout=4).json()
        curr = w_res.get("current", {})
        temp = curr.get("temperature_2m", 28.5)
        hum = curr.get("relative_humidity_2m", 65)
        rain = curr.get("rain", 10.0)
        wind = curr.get("wind_speed_10m", 12.0)
    except Exception:
        temp, hum, rain, wind = 28.5, 65, 10.0, 12.0

    weather_records.append({
        "venue": vd["venue"],
        "city": vd["city"],
        "temperature": round(temp, 1),
        "humidity": int(hum),
        "rain_probability": round(rain, 1),
        "wind_speed": round(wind, 1)
    })

df_weather = pd.DataFrame(weather_records)

# 5. News Sentiment
news_records = []
sentiments = ["Positive", "High Form", "Tactical Focus Needed"]

for p in players_list:
    news_records.append({
        "player": p["name"],
        "headline": f"{p['name']} maintaining optimal tactical readiness.",
        "source": "Cricket Intelligence API",
        "published_date": "2026-08-25",
        "sentiment": np.random.choice(sentiments)
    })

df_news = pd.DataFrame(news_records)

# 6. Master Fusion Engine
fusion_rows = []
for _, p in df_players.iterrows():
    pid = p["player_id"]
    pname = p["name"]
    
    p_bat = df_batting[df_batting["player_id"] == pid]
    p_bowl = df_bowling[df_bowling["player_id"] == pid]
    p_news = df_news[df_news["player"] == pname]
    p_w = df_weather[df_weather["venue"] == p["stadium"]]
    
    runs = p_bat["runs"].values[0] if not p_bat.empty else 0
    avg = p_bat["average"].values[0] if not p_bat.empty else 0.0
    sr = p_bat["strike_rate"].values[0] if not p_bat.empty else 0.0
    wkts = p_bowl["wickets"].values[0] if not p_bowl.empty else 0
    econ = p_bowl["economy"].values[0] if not p_bowl.empty else 0.0
    sentiment = p_news["sentiment"].values[0] if not p_news.empty else "Positive"
    
    temp = p_w["temperature"].values[0] if not p_w.empty else 28.0
    hum = p_w["humidity"].values[0] if not p_w.empty else 65.0
    rain = p_w["rain_probability"].values[0] if not p_w.empty else 10.0
    
    form_scores = [str(np.random.randint(20, 110)) for _ in range(5)]
    
    fusion_rows.append({
        "player": pname,
        "team": p["team"],
        "runs": runs,
        "average": avg,
        "strike_rate": sr,
        "wickets": wkts,
        "economy": econ,
        "venue": p["stadium"],
        "temperature": temp,
        "humidity": hum,
        "rain_probability": rain,
        "recent_form": ", ".join(form_scores),
        "news_sentiment": sentiment,
        "opponent": "Australia" if p["team"] == "India" else "India"
    })

df_fusion = pd.DataFrame(fusion_rows)

# Save to Excel
excel_path = "data/processed/fused_cricket_data.xlsx"
with pd.ExcelWriter(excel_path, engine="openpyxl") as writer:
    df_players.to_excel(writer, sheet_name="Players", index=False)
    df_batting.to_excel(writer, sheet_name="Batting", index=False)
    df_bowling.to_excel(writer, sheet_name="Bowling", index=False)
    df_matches.to_excel(writer, sheet_name="Matches", index=False)
    df_weather.to_excel(writer, sheet_name="Weather", index=False)
    df_news.to_excel(writer, sheet_name="News", index=False)
    df_fusion.to_excel(writer, sheet_name="Final Fusion", index=False)

print(f"✨ SUCCESS! Re-generated dataset with correct player-team mappings in '{excel_path}'")
