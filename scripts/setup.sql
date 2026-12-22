-- Tables and roles that football-intelligence expects before its first run.
-- Understat and FBref can't be scraped here, so their tables stay empty.
create role football_ro login password 'football_ro';

create table understat_players (
    id bigint, player_name text, games int, "time" int, goals int, assists int,
    shots int, key_passes int, "xG" float, "xA" float, npg int, "npxG" float,
    "xGChain" float, "xGBuildup" float, position text, team_title text,
    yellow_cards int, red_cards int
);

create table fbref_standard (
    player text, team text, pos text, age text, "Playing Time_MP" int,
    "Playing Time_Starts" int, "Playing Time_Min" int, "Playing Time_90s" float,
    "Performance_Gls" int, "Performance_Ast" int, "Performance_G+A" int,
    "Performance_G-PK" int, "Performance_PK" int, "Performance_CrdY" int,
    "Performance_CrdR" int, "Per 90 Minutes_Gls" float, "Per 90 Minutes_Ast" float,
    "Per 90 Minutes_G+A" float
);

create table model_predictions (
    id serial primary key, player_id bigint, player_name text, player_position text,
    team text, made_at_gw int, value float, predicted_next3 float,
    covers_gw_start int, covers_gw_end int, season text, model_trained_at text,
    actual_next3 float, created_at timestamptz default now()
);
