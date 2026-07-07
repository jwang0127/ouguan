#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import json
import math
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
OUT_DATE = "20260708"
TARGET_BJT_DATE = "2026-07-08"
BJT = timezone(timedelta(hours=8))
SPORTTERY_SOURCE = Path(r"C:\Users\Administrator\Documents\世界杯预测\data\20260708.json")

TEAM_ZH = {
    "Sabah": "萨巴赫",
    "The New Saints": "新圣徒",
    "Lincoln Red Imps": "林肯红魔",
    "Inter Escaldes": "英特埃斯卡尔德斯",
    "Ararat-Armenia": "阿拉特亚美尼亚",
    "Riga": "里加",
    "Kauno Zalgiris": "考诺萨基列斯",
    "Drita": "德利塔",
    "Vardar": "瓦尔达尔",
    "KuPS Kuopio": "库普斯",
    "Floriana": "弗洛里亚纳",
    "Shamrock Rovers": "沙姆洛克流浪",
    "Tre Fiori": "特雷菲奥里",
    "Larne": "拉恩",
    "Borac": "巴尼亚卢卡战士",
    "Levski Sofia": "索菲亚列夫斯基",
    "Klaksvik": "克拉克斯维克",
    "Atert Bissen": "比森阿泰尔",
    "Vikingur Reykjavik": "雷克雅未克维京人",
    "Gyori ETO": "杰尔",
    "Kairat Almaty": "阿拉木图凯拉特",
    "Sutjeska": "苏捷斯卡",
    "Flora Tallinn": "塔林弗洛拉",
    "Iberia Tbilisi": "第比利斯伊比利亚",
    "Vitebsk": "维捷布斯克",
    "Universitatea Craiova": "克拉约瓦大学",
    "Petrocub": "佩特罗库布",
    "Egnatia": "埃格纳蒂亚",
    "Mjallby": "米亚尔比",
    "Crvena Zvezda": "贝尔格莱德红星",
    "Hapoel Beer-Sheva": "贝尔谢巴工人",
    "Omonoia": "奥莫尼亚",
    "Slovan Bratislava": "布拉迪斯拉发斯洛万",
    "Celje": "采列",
}


def zh_team(name: str) -> str:
    return TEAM_ZH.get(name, name)


def zh_match(home: str, away: str) -> str:
    return f"{zh_team(home)} 对阵 {zh_team(away)}"


def zh_round(round_name: str) -> str:
    return {
        "First qualifying round - 1st leg": "第一轮资格赛首回合",
    }.get(round_name, round_name)


def zh_path(path: str) -> str:
    out = path.replace("Winner faces ", "胜者下轮对阵")
    out = out.replace("Conference League third qualifying round", "欧协联第三轮资格赛")
    out = out.replace("Conference League qualifying", "欧协联资格赛")
    for team in sorted(TEAM_ZH, key=len, reverse=True):
        out = out.replace(team, TEAM_ZH[team])
    return out


def bjt_time(item: dict[str, Any]) -> str:
    return str(item["kickoff_bjt"]).split()[1]


def bjt_date(item: dict[str, Any]) -> str:
    return str(item["kickoff_bjt"]).split()[0]


SPORTTERY_TEAM_MAP = {
    "萨巴赫": "Sabah",
    "新圣徒": "The New Saints",
    "克拉克斯维克": "Klaksvik",
    "比森阿泰尔": "Atert Bissen",
    "雷克雅未克维京人": "Vikingur Reykjavik",
    "杰尔": "Gyori ETO",
}


SOURCES = [
    {
        "name": "UEFA Champions League qualifying fixtures",
        "url": "https://www.uefa.com/uefachampionsleague/news/02a6-20e5a8be4e63-ae971c582f8c-1000--champions-league-qualifying-fixtures-dates-how-it-works/",
        "used_for": "Official fixtures, dates, kick-off times, round structure and progression rules",
    },
    {
        "name": "UEFA rankings",
        "url": "https://www.uefa.com/nationalassociations/uefarankings/",
        "used_for": "Club coefficient and seeding concept",
    },
    {
        "name": "Football Coefficient",
        "url": "https://www.football-coefficient.eu/",
        "used_for": "Cross-check for club/country coefficient context",
    },
]


@dataclass(frozen=True)
class Fixture:
    match_id: str
    date: str
    kickoff_cet: str
    home: str
    away: str
    second_round_path: str
    loser_path: str

    @property
    def kickoff_bjt(self) -> str:
        dt = datetime.strptime(f"{self.date} {self.kickoff_cet}", "%Y-%m-%d %H:%M")
        return (dt.replace(tzinfo=timezone(timedelta(hours=2))).astimezone(BJT)).strftime("%Y-%m-%d %H:%M")


FIXTURES = [
    Fixture("q1-01", "2026-07-07", "18:00", "Sabah", "The New Saints", "Winner faces Vardar/KuPS Kuopio", "Conference League qualifying"),
    Fixture("q1-02", "2026-07-07", "18:00", "Lincoln Red Imps", "Inter Escaldes", "Winner faces Mjallby", "Conference League third qualifying round"),
    Fixture("q1-03", "2026-07-07", "18:00", "Ararat-Armenia", "Riga", "Winner faces Floriana/Shamrock Rovers", "Conference League qualifying"),
    Fixture("q1-04", "2026-07-07", "18:00", "Kauno Zalgiris", "Drita", "Winner faces Klaksvik/Atert Bissen", "Conference League qualifying"),
    Fixture("q1-05", "2026-07-07", "19:00", "Vardar", "KuPS Kuopio", "Winner faces Sabah/The New Saints", "Conference League qualifying"),
    Fixture("q1-06", "2026-07-07", "19:30", "Floriana", "Shamrock Rovers", "Winner faces Ararat-Armenia/Riga", "Conference League qualifying"),
    Fixture("q1-07", "2026-07-07", "20:30", "Tre Fiori", "Larne", "Winner faces Crvena Zvezda", "Conference League third qualifying round"),
    Fixture("q1-08", "2026-07-07", "20:30", "Borac", "Levski Sofia", "Winner faces Vitebsk/Universitatea Craiova", "Conference League qualifying"),
    Fixture("q1-09", "2026-07-07", "20:45", "Klaksvik", "Atert Bissen", "Winner faces Kauno Zalgiris/Drita", "Conference League qualifying"),
    Fixture("q1-10", "2026-07-07", "21:00", "Vikingur Reykjavik", "Gyori ETO", "Winner faces Hapoel Beer-Sheva", "Conference League qualifying"),
    Fixture("q1-11", "2026-07-08", "17:00", "Kairat Almaty", "Sutjeska", "Winner faces Omonoia", "Conference League qualifying"),
    Fixture("q1-12", "2026-07-08", "18:00", "Flora Tallinn", "Iberia Tbilisi", "Winner faces Slovan Bratislava", "Conference League qualifying"),
    Fixture("q1-13", "2026-07-08", "19:00", "Vitebsk", "Universitatea Craiova", "Winner faces Borac/Levski Sofia", "Conference League qualifying"),
    Fixture("q1-14", "2026-07-08", "19:00", "Petrocub", "Egnatia", "Winner faces Celje", "Conference League qualifying"),
]


def read_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8-sig"))


def odds_float(value: Any) -> float | None:
    try:
        if value in (None, ""):
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def logistic(x: float) -> float:
    return 1 / (1 + math.exp(-x))


def poisson(k: int, lam: float) -> float:
    return math.exp(-lam) * (lam**k) / math.factorial(k)


def normalize_probs(values: dict[str, float]) -> dict[str, float]:
    total = sum(values.values())
    return {key: value / total for key, value in values.items()}


def load_sporttery_ucl_odds() -> dict[str, Any]:
    payload = read_json(SPORTTERY_SOURCE, {})
    out: dict[str, Any] = {}
    for row in payload.get("matches", []):
        if row.get("leagueCode") != "UCL":
            continue
        home = SPORTTERY_TEAM_MAP.get(str(row.get("home", "")))
        away = SPORTTERY_TEAM_MAP.get(str(row.get("away", "")))
        if not home or not away:
            continue
        odds = row.get("odds") or {}
        had = odds.get("had") or {}
        out[f"{home}|{away}"] = {
            "lottery_id": row.get("id"),
            "match_num": row.get("matchNumStr"),
            "updated_at": row.get("lastUpdateTime") or payload.get("lastUpdateTime"),
            "home": odds_float(had.get("home")),
            "draw": odds_float(had.get("draw")),
            "away": odds_float(had.get("away")),
            "had": odds.get("had") or {},
            "hhad": odds.get("hhad") or {},
            "ttg": odds.get("ttg") or {},
            "crs": odds.get("crs") or {},
            "hafu": odds.get("hafu") or {},
        }
    return out


def market_probs(match_key: str, odds: dict[str, Any]) -> dict[str, float] | None:
    row = odds.get(match_key)
    if not row:
        return None
    raw = {key: 1 / float(row[key]) for key in ("home", "draw", "away") if row.get(key)}
    return normalize_probs(raw) if len(raw) == 3 else None


def total_goal_target(row: dict[str, Any] | None, strength_signal: float) -> float:
    if row and row.get("ttg"):
        priced = []
        for key, value in row["ttg"].items():
            if not key.startswith("s") or key == "updatedAt":
                continue
            odd = odds_float(value)
            if not odd:
                continue
            total = 7 if key == "s7" else int(key[1:])
            priced.append((odd, total))
        if priced:
            best_odd, best_total = min(priced)
            if best_total >= 3:
                return 3.05
            if best_total == 2 and abs(strength_signal) > 0.65:
                return 2.65
            return max(2.15, min(3.25, best_total + 0.15))
    return 2.55 + min(0.55, abs(strength_signal) * 0.25)


def outcome_from_score(home_goals: int, away_goals: int) -> str:
    if home_goals > away_goals:
        return "home"
    if home_goals < away_goals:
        return "away"
    return "draw"


def score_matrix(home_xg: float, away_xg: float) -> list[dict[str, Any]]:
    rows = []
    for h in range(6):
        for a in range(6):
            prob = poisson(h, home_xg) * poisson(a, away_xg)
            rows.append({"score": f"{h}-{a}", "probability": prob, "total_goals": h + a, "outcome": outcome_from_score(h, a)})
    total = sum(row["probability"] for row in rows)
    for row in rows:
        row["probability"] = row["probability"] / total
    return sorted(rows, key=lambda row: row["probability"], reverse=True)


def score_weight_from_market(score: str, market_row: dict[str, Any] | None) -> float:
    if not market_row or not market_row.get("crs"):
        return 0.0
    odd = odds_float(market_row["crs"].get(score))
    if not odd:
        return 0.0
    return 1 / odd


def rerank_scores(matrix: list[dict[str, Any]], market_row: dict[str, Any] | None, target_total: float) -> list[dict[str, Any]]:
    max_model = max(row["probability"] for row in matrix) or 1.0
    max_market = max((score_weight_from_market(row["score"], market_row) for row in matrix), default=0.0) or 1.0
    ranked = []
    for row in matrix:
        total_fit = 1 - min(1, abs(row["total_goals"] - target_total) / 4)
        market_fit = score_weight_from_market(row["score"], market_row) / max_market
        model_fit = row["probability"] / max_model
        score = model_fit * 0.52 + market_fit * 0.36 + total_fit * 0.12
        if target_total >= 2.55 and row["total_goals"] == 3:
            score += 0.16
        if target_total >= 2.55 and row["total_goals"] <= 1:
            score -= 0.18
        copied = dict(row)
        copied["rank_score"] = score
        copied["market_odds"] = (market_row or {}).get("crs", {}).get(row["score"])
        ranked.append(copied)
    return sorted(ranked, key=lambda row: row["rank_score"], reverse=True)


def pick_scores(matrix: list[dict[str, Any]], main_outcome: str, market_row: dict[str, Any] | None, target_total: float) -> dict[str, Any]:
    ranked = rerank_scores(matrix, market_row, target_total)
    main_pool = [row for row in ranked if row["outcome"] == main_outcome] or ranked
    draw_pool = [row for row in matrix if row["outcome"] == "draw"]
    upset_outcome = "away" if main_outcome == "home" else "home"
    upset_pool = [row for row in ranked if row["outcome"] == upset_outcome]
    draw_ranked = [row for row in ranked if row["outcome"] == "draw"]
    tail_pool = [
        row for row in ranked
        if row["total_goals"] >= 3 and row["score"] not in {main_pool[0]["score"]}
    ]
    return {
        "main_score": main_pool[0]["score"],
        "safe_scores": [row["score"] for row in main_pool[:2]],
        "draw_protection": [row["score"] for row in (draw_ranked or draw_pool)[:2]],
        "upset_score": upset_pool[0]["score"] if upset_pool else (draw_ranked or draw_pool)[0]["score"],
        "tail_scores": [row["score"] for row in tail_pool[:3]],
        "top_scores": ranked[:8],
    }


def model_match(fixture: Fixture, strengths: dict[str, Any], odds: dict[str, Any]) -> dict[str, Any]:
    home = strengths[fixture.home]
    away = strengths[fixture.away]
    rating_gap = home["rating"] - away["rating"]
    coef_gap = home["coefficient"] - away["coefficient"]
    country_gap = home["country_strength"] - away["country_strength"]
    seed_gap = (1 if home.get("seeded") else 0) - (1 if away.get("seeded") else 0)
    home_edge = 4.0

    strength_signal = (rating_gap + home_edge) * 0.055 + coef_gap * 0.018 + country_gap * 0.012 + seed_gap * 0.18
    home_raw = logistic(strength_signal)
    away_raw = logistic(-strength_signal)
    draw_raw = 0.28 + max(0, 0.08 - abs(strength_signal) * 0.03)
    model_probs = normalize_probs({"home": home_raw, "draw": draw_raw, "away": away_raw})

    key = f"{fixture.home}|{fixture.away}"
    market_row = odds.get(key)
    market = market_probs(key, odds)
    if market:
        probs = normalize_probs({k: model_probs[k] * 0.72 + market[k] * 0.28 for k in model_probs})
        market_note = "market odds blended"
    else:
        probs = model_probs
        market_note = "no market odds snapshot; coefficient/form model only"

    target_total = total_goal_target(market_row, strength_signal)
    tempo = target_total + abs(strength_signal) * 0.12
    home_share = 0.48 + (probs["home"] - probs["away"]) * 0.42
    home_xg = max(0.45, min(2.65, tempo * home_share))
    away_xg = max(0.35, min(2.35, tempo - home_xg))
    matrix = score_matrix(home_xg, away_xg)
    main_outcome = max(probs, key=probs.get)
    if max(probs.values()) < 0.43:
        main_outcome = "draw"
    if market_row:
        had = market_row.get("had") or {}
        draw_odd = odds_float(had.get("draw"))
        home_odd = odds_float(had.get("home"))
        away_odd = odds_float(had.get("away"))
        one_one = odds_float((market_row.get("crs") or {}).get("1-1"))
        if draw_odd and home_odd and away_odd and one_one:
            if draw_odd <= 3.15 and abs(home_odd - away_odd) <= 0.75 and one_one <= 6.5:
                main_outcome = "draw"
    scores = pick_scores(matrix, main_outcome, market_row, target_total)
    total_probs = {
        "0-1": sum(row["probability"] for row in matrix if row["total_goals"] <= 1),
        "2-3": sum(row["probability"] for row in matrix if 2 <= row["total_goals"] <= 3),
        "4+": sum(row["probability"] for row in matrix if row["total_goals"] >= 4),
    }
    advance_pick = fixture.home if probs["home"] >= probs["away"] else fixture.away
    confidence = max(probs.values())

    return {
        "match_id": fixture.match_id,
        "round": "First qualifying round - 1st leg",
        "home": fixture.home,
        "away": fixture.away,
        "kickoff_cet": f"{fixture.date} {fixture.kickoff_cet}",
        "kickoff_bjt": fixture.kickoff_bjt,
        "uefa_local_date": fixture.date,
        "second_round_path": fixture.second_round_path,
        "loser_path": fixture.loser_path,
        "probabilities_90min": probs,
        "expected_goals": {"home": round(home_xg, 2), "away": round(away_xg, 2)},
        "market_snapshot": market_row,
        "direction_90min": main_outcome,
        "advance_pick_over_two_legs": advance_pick,
        "goals_range": max(total_probs, key=total_probs.get),
        "total_goal_probabilities": total_probs,
        "score_prediction": scores,
        "confidence": confidence,
        "risk_tags": risk_tags(probs, fixture, home, away),
        "model_notes": [
            market_note,
            "first-leg model separates 90-minute result from two-leg advancement",
            "draw protection is raised when strength gap is narrow or away seeded side is stronger",
        ],
    }


def risk_tags(probs: dict[str, float], fixture: Fixture, home: dict[str, Any], away: dict[str, Any]) -> list[str]:
    tags = []
    if max(probs.values()) < 0.44:
        tags.append("方向分歧大，优先防平")
    if away.get("seeded") and probs["home"] >= probs["away"]:
        tags.append("客队种子/欧战经验带来次回合修正风险")
    if fixture.date == "2026-07-07" and fixture.kickoff_cet >= "20:30":
        tags.append("晚场节奏波动，比分尾部风险上升")
    if abs(home["rating"] - away["rating"]) <= 3:
        tags.append("实力接近，一球差或平局权重较高")
    return tags or ["主模型方向稳定，但首回合仍需控制比分尾部"]


def score_total(score: str) -> int:
    home_goals, away_goals = score.split("-")
    return int(home_goals) + int(away_goals)


def format_odd(value: Any) -> str:
    odd = odds_float(value)
    return "-" if odd is None else f"{odd:.2f}"


def hafu_pick_for_prediction(item: dict[str, Any]) -> str:
    direction = item["direction_90min"]
    probs = item["probabilities_90min"]
    if direction == "draw":
        return "dd"
    if direction == "home":
        return "hh" if probs["home"] >= 0.48 else "dh"
    return "aa" if probs["away"] >= 0.48 else "da"


def hafu_label(key: str) -> str:
    labels = {
        "hh": "胜/胜",
        "hd": "胜/平",
        "ha": "胜/负",
        "dh": "平/胜",
        "dd": "平/平",
        "da": "平/负",
        "ah": "负/胜",
        "ad": "负/平",
        "aa": "负/负",
    }
    return labels.get(key, key)


def market_pick_for_prediction(item: dict[str, Any]) -> dict[str, Any] | None:
    market = item.get("market_snapshot")
    if not market:
        return None

    direction = item["direction_90min"]
    main_score = item["score_prediction"]["main_score"]
    total = score_total(main_score)
    ttg_key = "s7" if total >= 7 else f"s{total}"
    hafu_key = hafu_pick_for_prediction(item)
    had = market.get("had") or {}
    ttg = market.get("ttg") or {}
    crs = market.get("crs") or {}
    hafu = market.get("hafu") or {}

    return {
        "match": zh_match(item["home"], item["away"]),
        "match_num": market.get("match_num", ""),
        "wdl": {"market": "胜平负", "pick": label(direction), "odds": odds_float(had.get(direction))},
        "total_goals": {"market": "总进球", "pick": f"{total}球", "odds": odds_float(ttg.get(ttg_key))},
        "score": {"market": "比分", "pick": main_score, "odds": odds_float(crs.get(main_score))},
        "hafu": {"market": "半全场", "pick": hafu_label(hafu_key), "odds": odds_float(hafu.get(hafu_key))},
    }


def odds_product(values: list[float | None]) -> float | None:
    result = 1.0
    for value in values:
        if value is None:
            return None
        result *= value
    return result


def parlay_payload(predictions: list[dict[str, Any]]) -> dict[str, Any]:
    rows = [row for row in (market_pick_for_prediction(item) for item in predictions) if row]
    sections = []
    for key, title in [
        ("wdl", "胜平负 n串"),
        ("total_goals", "总进球 n串"),
        ("score", "比分 n串"),
        ("hafu", "半全场 n串"),
    ]:
        legs = []
        for row in rows:
            leg = dict(row[key])
            leg["match"] = row["match"]
            leg["match_num"] = row["match_num"]
            legs.append(leg)
        sections.append(
            {
                "key": key,
                "title": title,
                "leg_count": len(legs),
                "legs": legs,
                "combined_odds": odds_product([leg.get("odds") for leg in legs]),
            }
        )
    return {"eligible_match_count": len(rows), "sections": sections}


def render_parlay_section(payload: dict[str, Any]) -> str:
    if payload["eligible_match_count"] == 0:
        return ""
    blocks = []
    for section in payload["sections"]:
        leg_rows = []
        for leg in section["legs"]:
            leg_rows.append(
                f"<tr><td>{leg['match_num']}</td><td>{leg['match']}</td><td>{leg['market']}</td>"
                f"<td>{leg['pick']}</td><td>{format_odd(leg.get('odds'))}</td></tr>"
            )
        combined = section.get("combined_odds")
        combined_text = "-" if combined is None else f"{combined:.2f}"
        blocks.append(
            f"""
            <div class="parlay-card">
              <h3>{section['title']}（{section['leg_count']}串1）</h3>
              <div class="table-wrap"><table><thead><tr><th>场次</th><th>比赛</th><th>玩法</th><th>模型选择</th><th>赔率</th></tr></thead><tbody>{''.join(leg_rows)}</tbody></table></div>
              <p class="combined">组合赔率估算：<strong>{combined_text}</strong></p>
            </div>
            """
        )
    return f"""
    <section class="summary" id="parlay">
      <h2>n 串组合参考</h2>
      <p class="note">只使用已开售且已完成欧足联赛程核对的中国竞彩网欧冠场次生成，不把未开售场次强行纳入组合。</p>
      {''.join(blocks)}
    </section>
    """


def render_index(predictions: list[dict[str, Any]]) -> str:
    rows = []
    cards_by_time: dict[str, list[str]] = {}
    parlays = parlay_payload(predictions)
    current_time = ""
    for item in sorted(predictions, key=lambda row: row["kickoff_bjt"]):
        time_label = bjt_time(item)
        if time_label != current_time:
            current_time = time_label
            rows.append(f"<tr class=\"time-band\"><td colspan=\"7\">北京时间 {time_label} 开赛</td></tr>")
        p = item["probabilities_90min"]
        score = item["score_prediction"]
        rows.append(
            f"<tr><td>{item['kickoff_bjt']}</td><td>{zh_match(item['home'], item['away'])}</td>"
            f"<td>{label(item['direction_90min'])}</td><td>{score['main_score']}</td>"
            f"<td>{item['goals_range']}</td><td>{zh_team(item['advance_pick_over_two_legs'])}</td>"
            f"<td>{item['confidence']:.0%}</td></tr>"
        )
        top_scores = "".join(
            f"<span>{row['score']} <b>{row['probability']:.0%}</b></span>" for row in score["top_scores"][:8]
        )
        tail_scores = " / ".join(score.get("tail_scores", [])[:3]) or "-"
        lottery = ""
        if item.get("market_snapshot") and item["market_snapshot"].get("match_num"):
            lottery = f"<p class=\"lottery\">{item['market_snapshot']['match_num']} 竞彩赔率</p>"
        risks = "".join(f"<li>{risk}</li>" for risk in item["risk_tags"])
        cards_by_time.setdefault(time_label, []).append(
            f"""
            <article class="match-card">
              <div class="match-head">
                <div><p>{zh_round(item['round'])} | 欧足联当地日期 {item['uefa_local_date']}</p><h2>{zh_team(item['home'])} <small>对阵</small> {zh_team(item['away'])}</h2>{lottery}</div>
                <time>{item['kickoff_bjt']} 北京时间</time>
              </div>
              <div class="metrics">
                <div><small>90分钟</small><strong>{label(item['direction_90min'])}</strong><em>主 {p['home']:.0%} / 平 {p['draw']:.0%} / 客 {p['away']:.0%}</em></div>
                <div><small>主比分</small><strong>{score['main_score']}</strong><em>稳胆 {' / '.join(score['safe_scores'])}</em></div>
                <div><small>总进球</small><strong>{item['goals_range']}</strong><em>预期进球 {item['expected_goals']['home']} - {item['expected_goals']['away']}</em></div>
                <div><small>两回合倾向</small><strong>{zh_team(item['advance_pick_over_two_legs'])}</strong><em>{zh_path(item['second_round_path'])}</em></div>
              </div>
              <div class="score-pool">{top_scores}</div>
              <p class="tail">平局保护：{' / '.join(score['draw_protection'])}；尾部防线：{tail_scores}；冷门：{score['upset_score']}</p>
              <ul>{risks}</ul>
            </article>
            """
        )
    card_sections = "".join(
        f"""
        <section class="time-layer">
          <h2>北京时间 {time_label} 开赛</h2>
          <div class="grid">{''.join(cards_by_time[time_label])}</div>
        </section>
        """
        for time_label in sorted(cards_by_time)
    )
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>欧冠资格赛预测看板</title>
  <style>{css()}</style>
</head>
<body>
  <header>
    <p>2026/27 赛季欧洲冠军联赛</p>
    <h1>7月8日欧冠资格赛预测看板</h1>
    <span>生成时间：{datetime.now(BJT).strftime("%Y-%m-%d %H:%M")} 北京时间</span>
  </header>
  <main>
    <section class="summary">
      <h2>北京时间 {TARGET_BJT_DATE} 分时总览</h2>
      <div class="table-wrap"><table><thead><tr><th>北京时间</th><th>比赛</th><th>方向</th><th>主比分</th><th>总进球</th><th>两回合倾向</th><th>信心</th></tr></thead><tbody>{''.join(rows)}</tbody></table></div>
    </section>
    {render_parlay_section(parlays)}
    {card_sections}
    <section class="sources">
      <h2>数据与模型说明</h2>
      <p>赛程以欧足联官方资格赛页面为准；本页只展示北京时间 {TARGET_BJT_DATE} 开赛的欧冠资格赛首回合。已开售的周二201/202/203 接入中国竞彩网胜平负、总进球、比分和半全场赔率；未开售场次只用欧战系数和资格赛首回合模型，赔率维度降权。</p>
      <p>以上仅为公开信息整理后的娱乐分析，不构成投注建议。</p>
    </section>
  </main>
</body>
</html>"""


def label(direction: str) -> str:
    return {"home": "主胜", "draw": "平局", "away": "客胜"}[direction]


def css() -> str:
    return """
*{box-sizing:border-box}body{margin:0;font-family:Arial,'Microsoft YaHei',sans-serif;background:#f4f7f6;color:#15201d}header{padding:32px 5vw;background:#12332c;color:white}header p{margin:0 0 8px;color:#9ed8c7;text-transform:uppercase;letter-spacing:.08em}h1{margin:0;font-size:34px}header span{display:block;margin-top:12px;color:#c8ded7}main{max-width:1240px;margin:0 auto;padding:28px 20px}.summary,.sources,.time-layer{background:white;border:1px solid #dce6e2;border-radius:8px;padding:20px;margin-bottom:20px}.time-layer h2{margin:0 0 16px}.table-wrap{overflow:auto}table{width:100%;border-collapse:collapse}th,td{padding:12px 10px;border-bottom:1px solid #e6eeeb;text-align:left;white-space:nowrap}th{font-size:13px;color:#5b6d67;background:#f6faf8}.time-band td{background:#eaf4f0;color:#143b33;font-weight:700}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:18px}.match-card{background:white;border:1px solid #dce6e2;border-radius:8px;padding:18px}.match-head{display:flex;justify-content:space-between;gap:16px;border-bottom:1px solid #e6eeeb;padding-bottom:14px}.match-head p{margin:0 0 6px;color:#65746f;font-size:13px}.match-head h2{font-size:20px;margin:0}.lottery{margin-top:6px;color:#1f6f5b;font-weight:700}.match-head small{color:#72817c}.match-head time{font-weight:700;color:#1f6f5b;white-space:nowrap}.metrics{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:16px 0}.metrics div{background:#f6faf8;border:1px solid #e2ebe7;border-radius:8px;padding:12px;min-height:96px}.metrics small,.metrics em{display:block;color:#65746f;font-style:normal}.metrics strong{display:block;font-size:24px;margin:6px 0;color:#143b33}.score-pool{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0}.score-pool span{background:#eaf4f0;border:1px solid #d7e8e1;border-radius:999px;padding:7px 10px;font-size:13px}.tail{margin:10px 0;padding:10px 12px;background:#fff8e8;border:1px solid #ead7a7;border-radius:8px;color:#5d4a1f}.match-card ul{margin:12px 0 0;padding-left:20px;color:#455550}.sources p{line-height:1.75}@media(max-width:640px){h1{font-size:26px}.metrics{grid-template-columns:1fr}.match-head{display:block}.match-head time{display:block;margin-top:10px}}"""


def main() -> int:
    DATA_DIR.mkdir(exist_ok=True)
    strengths = read_json(DATA_DIR / "team_strength_overrides.json", {})
    odds = read_json(DATA_DIR / "market_odds.json", {})
    odds.update(load_sporttery_ucl_odds())
    fixtures_payload = [
        fixture.__dict__ | {"kickoff_bjt": fixture.kickoff_bjt}
        for fixture in FIXTURES
        if fixture.kickoff_bjt.startswith(TARGET_BJT_DATE)
    ]
    predictions = [
        prediction
        for prediction in (model_match(fixture, strengths, odds) for fixture in FIXTURES)
        if bjt_date(prediction) == TARGET_BJT_DATE
    ]
    parlays = parlay_payload(predictions)
    write_json(DATA_DIR / f"fixtures_{OUT_DATE}.json", {"source": SOURCES[0], "matches": fixtures_payload})
    write_json(DATA_DIR / f"predictions_{OUT_DATE}.json", {"date_range": OUT_DATE, "matches": predictions})
    write_json(DATA_DIR / f"parlay_{OUT_DATE}.json", parlays)
    write_json(DATA_DIR / "market_odds.json", odds)
    write_json(DATA_DIR / "sources.json", SOURCES)
    (ROOT / "index.html").write_text(render_index(predictions), encoding="utf-8")
    print(f"Generated {ROOT / 'index.html'}")
    print(f"Generated {DATA_DIR / f'predictions_{OUT_DATE}.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
