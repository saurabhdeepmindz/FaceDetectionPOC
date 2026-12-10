# The evaluation command (accuracy runs)

Version 0.1 - 9 December 2026. For: the person who measures accuracy for a tenant (TEN-10-006). Not reachable through the console or the API.

## What it does
It reads a file of labelled scores, works out FAR, FRR (and APCER, BPCER when spoof trials are included) and the two curves, and stores **one run, as numbers only**. The Accuracy and Speed Dashboard then shows it ("No evaluation run yet" disappears). No picture and no template is read or kept.

## The scores file
A CSV with exactly two columns:
```
kind,score
genuine,0.91
impostor,0.12
attack,0.20
bona_fide,0.88
```
`kind` is `genuine` (same person), `impostor` (different person), `attack` (a spoof attempt) or `bona_fide` (a real person on the spoof check). `score` is 0 to 1; a score at or above the threshold is accepted. The set needs genuine and impostor trials, or attack and bona fide trials, or both. The recognition pipeline's trial runner makes the file; until the real models are in place a file made by hand or by a stand-in can be used to try the command.

## Run it
From `source-code/backend`, with the environment of the admin API plus `EVALUATION_DATABASE_URL` (the database **owner** role; the application roles can only read these tables):
```
python scripts/evaluate.py --tenant <tenant id> --scores scores.csv --dataset "ABC set" --model-version m1 --operator you@your-company.org [--threshold 0.5] [--liveness-threshold 0.5]
```
It prints `Stored evaluation run <id>.` Two audit entries are written: one when the run starts (who, when, data set, model version) and one with the run id. A failure part way stores nothing. A digest of everything stored is kept with the run, so a change made behind the application can be found.
