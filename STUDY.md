# Can readers recover the mathematics?

Run `python study.py` for descriptive measurements on 12 synthetic paired statements in [study.py](study.py). Each item includes an ordinary sentence, controlled text, manually specified Lean target and a yes/no interpretation probe. False mathematical statements are deliberate. The question concerns what the text asserts. The ordinary versions and answer keys still require independent human review.

| Representation | Words | Median words per item | Characters |
| --- | ---: | ---: | ---: |
| Ordinary | 164 | 14 | 865 |
| Canonical | 209 | 17 | 1114 |
| Compact | 209 | 17 | 974 |

Word counts split on whitespace after removing parentheses. Canonical grouping depth has median 4 and maximum 6. Compact display removes one outer level and 140 characters overall. It still takes about 27% more words and 13% more characters than ordinary prose. Explicit scope may help a reader even as length increases. These measures cannot estimate comprehension. No human responses have been collected.

## Pilot procedure

1. Have independent mathematicians adjudicate each source, target and probe before freezing a study version. Use a separate set of unseen paper examples for confirmatory evaluation. Balance fields, experience and language backgrounds. Obtain any required institutional approvals and consent before data collection.
2. Assign shuffled consecutive numeric session codes in pairs (0 and 1, 2 and 3, etc.). Run `python study.py --pilot 0 --out session0.jsonl` locally with a fresh file per reader. Do not expose the code or keys to participants. Each reader sees each item once, six in each form. Paired codes see reversed formats in identical randomized order. Each condition has three yes and three no keys. Readers receive the same definitions. No feedback or backtracking.
3. Run `python score.py session*.jsonl` on completed sessions. The primary outcome is accuracy with unsure counted as incorrect. Secondary outcomes are time including the probe, uncertainty and reported ease. The tool gives within-reader differences for accuracy, median latency and median ease. Inspect missing sessions separately. Keep response files private.
4. Report per-item errors, order and carryover effects. Similar questions can reveal the contrast. In a larger study randomize item families between participants and isolate minimal pairs. Pre-register a meaningful accuracy margin, power using pilot variance, and model reader and item effects jointly. Report uncertainty over both readers and items. Include Lean notation as a third arm for trained participants. Test shared definitions and longer contexts separately.
