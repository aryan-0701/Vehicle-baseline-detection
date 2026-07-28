def derive_baseline(match_results):

    ranked = match_results.sort_values(
        by="match_score",
        ascending=False
    )

    best_vehicle = ranked.iloc[0]

    return best_vehicle, ranked.head(10)