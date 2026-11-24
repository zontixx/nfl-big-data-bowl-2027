# Fast, Stable, and Still Not Enough

## What 10 Hz pass-rush tracking adds beyond the NFL Combine

Every new tracking source creates the same temptation: if we can see movement in more detail, we should also evaluate it more accurately. The 2027 NFL Big Data Bowl makes that idea testable. High-frequency sensors capture an entire combine pass-rush drill, revealing the first move, the turn, the sprint, and the stop.

Those details are real, and some are highly repeatable. The central question is different: do they improve a personnel decision after body size and existing athletic evaluation are already known?

Using 225 combine pass-rush attempts from 118 defensive linemen, I compared stable tracking features with first-season pressure generation in the NFL. Maximum speed looked useful in isolation. It did not add measurable information after controlling for weight, NGS athleticism, edge-versus-interior role, and draft year.

The result is not an argument that tracking is useless. It is an argument for a higher standard: repeatable movement is worth describing, but it should not become a ranking input until it demonstrates incremental value.

## Data and outcome

The competition data include combine measurements, 10 Hz optical tracking, and play-level NFL outcomes for players drafted or signed from 2023 through 2025. I focused on defensive linemen in `PASS_RUSH_DRILL`, the largest standardized position drill available. The sample contained 225 attempts. Most players completed two mirrored attempts, which allowed a direct test of whether a measured behavior repeated within the same player.

I excluded tail time after four seconds. The median attempt lasted 4.4 seconds, and a few longer recordings contained extra movement after the useful drill window. Each coordinate track was reordered by time and path distance was recalculated from `x/y`; the supplied frame-distance column was not used directly.

The NFL outcome was pressure generation during a player's first regular season. I retained defensive pass plays, removed plays nullified by penalty, and kept `C`, `I`, `S`, and `IN` pass results. A pass-rush snap required a recorded `player_get_off`. A pressure event was a rush snap with a recorded `time_to_pressure`.

The full regular-season sample contained 23,929 pass-rush snaps and 2,436 pressure events, or 10.2%. The primary analysis used players with at least 50 first-season pass-rush snaps. That left 61 defensive linemen: 17 from 2023, 21 from 2024, and 23 from 2025.

![Figure 1. Cohort construction and draft-class balance](../figures/fig1_cohort.png)

**Figure 1. Cohort construction and draft-class balance.** From 118 tracked defensive linemen, 98 appeared on a qualifying regular-season pass play and 61 met the primary exposure threshold. The final two rows are non-exclusive sensitivity subsets.

## What the drill measures

After reflecting mirrored attempts into a common orientation, the drill has a recognizable structure. Players begin with a lateral burst, transition upfield, and reach their highest speeds late. Two players can share a peak speed while reaching it at different points, so a single final number ignores how the movement was produced.

![Figure 2. Combine pass-rush trajectories and speed profile](../figures/fig2_trajectories.png)

**Figure 2. The drill combines an early lateral burst with a late sprint.** Panel A shows all evaluable attempts reflected into a common direction, with one attempt highlighted. Panel B shows the median speed profile and interquartile range over the first four seconds.

I calculated time to two and five yards, distance at 0.5 and one second, speed at one, two, and 3.5 seconds, maximum speed, path distance, direction change, acceleration, and deceleration. These are descriptive measures first. Whether they are stable player traits is a separate empirical question.

## Not every sensor feature is a player trait

The two-attempt design provides a clean internal check. For 106 players, I correlated the first and second attempt for every feature. This is not a test of whether the player is good. It asks whether the same measurement would return a similar answer on another attempt.

The stable features were the least dramatic ones. Time to five yards, time to two yards, initial two-yard speed, one-second distance, and one-second speed all had correlations around 0.69 to 0.71. Maximum speed had a reliability of 0.61.

The more intuitive measures were less dependable. Peak acceleration had a reliability of only 0.25. Reacceleration after the sharpest turn reached 0.23. Path efficiency reached 0.20. A single excellent or poor acceleration spike should not be treated as a durable weakness or strength.

![Figure 3. Test-retest reliability of motion features](../figures/fig3_reliability.png)

**Figure 3. Reliability separates stable movement summaries from noisy single-attempt events.** Panel A ranks features by between-attempt Spearman correlation. Panel B contrasts maximum speed with peak acceleration.

Averaging two noisy attempts does not fix a measurement that changes substantially from trial to trial.

## A promising raw signal

I selected maximum speed as the primary candidate for two reasons. It was one of the most reliable features, and it had the strongest unadjusted relationship with first-season pressure rate.

Across the 61-player cohort, the Spearman correlation was 0.38, with a p-value of 0.002. A simple linear fit also trended upward. That result is strong enough to justify a closer look and exactly the kind of early signal that can be overinterpreted.

![Figure 4. Raw and adjusted speed associations](../figures/fig4_adjustment.png)

**Figure 4. The raw speed relationship does not survive adjustment.** Panel A shows maximum speed against pressure rate, with point size representing pass-rush snaps and color representing weight. Panel B compares quasibinomial odds ratios with 95% confidence intervals.

The unadjusted model estimated an odds ratio of 1.11 per one-standard-deviation increase in maximum speed. The confidence interval was 1.00 to 1.24.

After controlling for weight, NGS athleticism, edge-versus-interior role, and draft year, the estimate moved to 0.99. Its 95% confidence interval was 0.88 to 1.11. Adding maximum speed increased AIC from 377.63 to 379.55, so the more complex model was not preferred.

The 40-yard subsample produced the same pattern. Among the 45 players with a recorded 40 time, the adjusted odds ratio was 0.95 with a confidence interval of 0.83 to 1.08.

Using the slower of each player's two drill sides did not rescue the signal. In 56 players with both directions, the adjusted odds ratio was 0.94, with a confidence interval of 0.85 to 1.04.

A 1,000-replicate player bootstrap widened the intervals further. The main maximum-speed model had a bootstrap odds ratio of 0.99 and a 95% interval of 0.89 to 1.27. The data therefore do not establish an effect, but neither do they rule out a moderate one.

## Why the apparent relationship appeared

Maximum speed was negatively correlated with weight at -0.59. It was nearly uncorrelated with NGS athleticism at 0.12, but only moderately related to the 40-yard dash at -0.50.

That pattern makes a simple interpretation unreliable. Faster combine traces in this drill partly identify a body type and positional archetype. Point guards and edge rushers do not face the same physical constraints. Once role and size enter the model, the remaining speed variation is not associated with more pressure in this sample.

Pressure is not produced by speed alone. Alignment, hand placement, the quarterback's drop, coverage duration, and the teammate on the other side all enter the play-level outcome, while the combine drill does not.

## The outcome is measurable but contextual

A null result could be dismissed if the NFL outcome were pure noise. It is not.

Across 1,000 random within-season splits of each player's pass-rush snaps, the median Spearman-Brown reliability of pressure rate was 0.72. The 95% interval across splits was 0.60 to 0.81. A player's pressure rate carries a real within-season signal.

The signal is less stable across seasons. For players with at least 25 pass-rush snaps in both seasons, Spearman correlation was 0.57 from 2023 to 2024, 0.45 from 2023 to 2025, and 0.50 from 2024 to 2025.

![Figure 5. Within- and cross-season outcome stability](../figures/fig5_outcome_stability.png)

**Figure 5. Pressure rate is measurable, but not a fixed personal trait.** Panel A shows 1,000 random split-half reliabilities. Panel B shows season-to-season correlations with bootstrap intervals.

This distinction is important. The first-season outcome is useful for evaluation, but it also depends on role and environment. A coaching staff should expect pressure output to move when alignment, snap count, or the surrounding pass rush changes.

## Who is missing

Twenty of the 118 tracked defensive linemen had no qualifying regular-season pass-rush snap. Their absence was not random. Among drafted players, 9% were missing; among undrafted free agents, 41% were missing.

The players without outcomes also had a lower median NGS athleticism score: 65 versus 73 among observed players.

![Figure 6. Selection in the complete-case cohort](../figures/fig6_selection.png)

**Figure 6. Complete-case findings do not automatically generalize to undrafted prospects.** Panel A shows outcome availability by draft status. Panel B compares the NGS athleticism distribution.

The 61-player complete-case analysis answers a narrow question: among defensive linemen who earned enough first-season pass-rush work, did combine tracking add information beyond established measures? It does not estimate how tracking would perform across the entire undrafted population.

## What teams should do with the result

The practical value of a tracking feature depends on two standards. First is measurement quality. If a feature cannot repeat within the same drill, it should not receive a large weight in evaluation. Use medians across attempts and avoid ranking players from a single peak acceleration or path-efficiency value.

The second is incremental value. A stable and intuitive variable can still be redundant with information the team already possesses. Maximum speed in this drill passed the repeatability test but failed to improve the adjusted model.

A narrow set of metrics remains useful for description. Time to two and five yards, initial distance, and early speed can help coaches discuss how a lineman enters and transitions through a drill.

They should not replace body size, established athletic scores, scheme fit, or game film. Nor should a single season of pressure output become a stable label. Require at least 50 pass-rush snaps for an early view, and continue updating the estimate as the role changes.

![Figure 7. Evidence-based playbook for teams](../figures/fig7_playbook.png)

**Figure 7. Evidence-based uses of combine tracking.** Tracking can describe movement and support training conversations. The current evidence does not support using maximum speed as an independent prospect-ranking signal.

## Limitations

The primary cohort contains 61 players, enough for wide confidence intervals but not enough to establish the absence of a meaningful relationship. The analysis covers one drill and one position family, and the edge-versus-interior control is coarse.

Pressure presence does not record a formal pass-rush win, whether pressure came from the player or a teammate, or how the quarterback's movement altered the play. The first-season restriction avoids unequal career exposure but ignores later development. Missingness is also related to draft status and athletic score, so complete-case estimates should not be treated as representative of every entrant.

## Conclusion

The 10 Hz pass-rush drill reveals genuine movement detail. Short-distance timing and early speed repeat across attempts. Pressure rate contains meaningful within-season signal. The headline association between maximum speed and pressure, however, disappears once the model respects body size, role, and existing athletic evaluation.

That is the useful lesson for NFL decision-makers. A sensor captures more information than a stopwatch, but more information is not automatically more predictive. Tracking earns a place in personnel decisions only after it beats the information a team already has.

Detailed movement can improve how we describe a player. Ranking that player requires one more test: show what the tracking feature adds.

## Reproducibility

All calculations, model estimates, bootstrap intervals, tables, and figures are generated in the [public Kaggle notebook](https://www.kaggle.com/code/zhangxxu/bdb2027-final).

Data citation: Michael Lopez, Ally Blake, Tom Bliss, Addison Howard, and Paul Mooney. *NFL Big Data Bowl 2027*. Kaggle, 2026.
