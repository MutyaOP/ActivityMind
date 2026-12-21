"""AI-модульді синтетикалық қатарларда бағалау.
Іске қосу: файлды ai-module қапшығына көшіріп, python evaluate_ai.py"""
from datetime import date, timedelta

import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score
from sklearn.preprocessing import StandardScaler

import analyzer

N, DAYS, START = 300, 56, date(2026, 9, 7)      # қатар саны, күн саны, басталуы (дүйсенбі)


def payload(focus, hours=None, **cols):
    days = {}
    for i in range(DAYS):
        days[str(START + timedelta(days=i))] = {
            "focus_sec": int(max(0, focus[i]) * 3600),
            **{name: float(values[i]) for name, values in cols.items()}}
    data = {"days": days, "include_last_day": True}
    if hours is not None:
        data["hours"] = [float(h) for h in hours]
    return data


def rate(make, found, seed):
    """Қорытынды шыққан қатарлардың үлесі, %."""
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(N):
        keys = [i["key"] for i in analyzer.collect_insights(make(rng))]
        hits += found(keys)
    return 100 * hits / N


def usual(rng):
    return np.clip(rng.normal(3.5, 1, DAYS), 0.2, None)


def trend(change):
    line = np.linspace(-change / 2, change / 2, DAYS)
    return lambda rng: payload(np.clip(3.5 + line + rng.normal(0, 1, DAYS), 0.05, None))


def friday(drop):
    def make(rng):
        focus = usual(rng)
        for i in range(DAYS):
            if (START + timedelta(days=i)).weekday() == 4:
                focus[i] *= 1 - drop
        return payload(focus)
    return make


def peak(share):
    def make(rng):
        hours = np.zeros(24)
        hours[8:20], hours[10:13] = (1 - share) / 9, share / 3
        hours = hours * np.clip(rng.normal(1, 0.15, 24), 0.3, 2)
        return payload(usual(rng), hours=hours * 180)
    return make


def habits(gain):
    def make(rng):
        done = rng.integers(0, 5, DAYS)
        focus = np.clip(rng.normal(3, 1, DAYS), 0.2, None) * np.where(done >= 2, 1 + gain, 1)
        return payload(focus, habits_done=done, habits_total=np.full(DAYS, 4))
    return make


def agent(focus, done, rest_share, rate_, tasks):
    tracked = focus * 3960
    rest = tracked * rest_share
    return payload(focus, habits_done=done, habits_total=np.full(DAYS, 4), tracked_sec=tracked,
                   rest_sec=rest, productive_sec=tracked - rest,
                   switches=np.round(focus * rate_), tasks_done=tasks)


def same_days(rng):
    """Барлық күн бір түрден: кез келген кластер – жалған қорытынды."""
    focus = np.clip(rng.normal(3.5, 1, DAYS), 0.3, None)
    share = rng.uniform(0.05, 0.3, DAYS)
    done = rng.integers(0, 5, DAYS)
    switch = rng.uniform(3, 9, DAYS)
    return agent(focus, done, share, switch, rng.integers(0, 4, DAYS)), None


def two_kinds(size):
    """Екі күн түрі; size – түрлердің айырмасы (0,5 әлсіз, 1 айқын)."""
    def make(rng):
        good = rng.random(DAYS) < 0.55
        w = good * size
        focus = np.clip(rng.normal(2.5 + 2 * w, 0.9), 0.3, None)
        done = np.clip(np.round(rng.normal(1.5 + 1.8 * w, 1)), 0, 4)
        share = np.clip(rng.normal(0.35 - 0.22 * w, 0.08), 0.02, 0.8)
        switch = np.clip(rng.normal(9 - 5 * w, 2), 1, None)
        tasks = np.clip(np.round(rng.normal(0.8 + 1.2 * w, 0.8)), 0, None)
        return agent(focus, done, share, switch, tasks), good
    return make


def cluster_rate(make, limit, seed):
    """Силуэт шегі limit болғандағы day_clusters үлесі, %."""
    saved, analyzer.MIN_SILHOUETTE = analyzer.MIN_SILHOUETTE, limit
    rng = np.random.default_rng(seed)
    hits = sum(bool(analyzer._day_clusters(analyzer.parse_days(make(rng)[0]))) for _ in range(N))
    analyzer.MIN_SILHOUETTE = saved
    return 100 * hits / N


def rand_index(make, seed):
    rng, scores = np.random.default_rng(seed), []
    for _ in range(N):
        data, good = make(rng)
        x = StandardScaler().fit_transform(analyzer.day_features(analyzer.parse_days(data)).to_numpy())
        scores.append(adjusted_rand_score(good, KMeans(2, n_init=10, random_state=0).fit_predict(x)))
    return float(np.mean(scores))


if __name__ == "__main__":
    has = lambda text: (lambda keys: any(text in k for k in keys))
    print("Тренд жоқ:", rate(lambda r: payload(usual(r)), has("trend"), 1))
    for t in (1.5, 2, 3, 4):
        print(f"Тренд {t} сағ:", (rate(trend(t), has("trend_up"), 2) + rate(trend(-t), has("trend_down"), 3)) / 2)
    print("Әлсіз күн жоқ:", rate(lambda r: payload(usual(r)), has("weekday"), 4))
    for d in (0.4, 0.5, 0.6, 0.8):
        print(f"Жұма -{d:.0%}:", rate(friday(d), has("weekday_weak_4"), 5))
    for s in (0.25, 0.4, 0.45, 0.5, 0.6):
        print(f"Шың {s:.0%}:", rate(peak(s), has("peak_hours"), 6 if s == 0.25 else 7))
    for g in (0, 0.3, 0.5, 0.7):
        print(f"Әдеттер +{g:.0%}:", rate(habits(g), has("habits_boost"), 9 if g else 8))
    for limit in (0.2, 0.25, 0.3, 0.35):
        row = [cluster_rate(same_days, limit, 11)] + [cluster_rate(two_kinds(z), limit, 21) for z in (0.5, 0.75, 1.0)]
        print(f"Силуэт шегі {limit}: біртекті {row[0]:.0f}, әлсіз {row[1]:.0f}, орташа {row[2]:.0f}, айқын {row[3]:.0f}")
    print("Рэнд индексі (айқын):", round(rand_index(two_kinds(1.0), 21), 3))
