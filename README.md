# Exoplanet finder

Finding planets around other stars from the tiny dips they cause in starlight, using data from NASA's Kepler space telescope.

When a planet passes in front of its star, the star looks slightly dimmer for a few hours. This project searches thousands of labeled stars for those dips, then aims to try the same method on stars it has never seen.

![Brightness over time for three stars with planets and three without](figures/example_light_curves.png)

## What the data shows so far

| | Stars | With a planet |
|---|---|---|
| Training set | 5,087 | 37 (0.73%) |
| Test set | 570 | 5 (0.88%) |

- Planets are so rare that always answering "no planet" is 99.3% accurate and finds nothing. This project reports **planets found** and **false alarms** instead.
- Looking for deep dips alone finds 19 of the 37 training planets, with 1,714 false alarms. Dips that *repeat on a schedule* look like the better clue.
- Cleaning the curves cuts those false alarms to 427 with the same 19 planets found. Most of the gain comes from ignoring moments when the telescope glitched and many stars jumped at once.
- The test set stays closed until the final model is chosen.

![One star before and after cleaning: the planet's regular dips stand out afterwards](figures/cleaned_star.png)

## Notebooks

1. [Explore the data](notebooks/01_explore_data.ipynb)
2. [Smooth out slow wobbles and spikes](notebooks/02_clean_curves.ipynb)

## Roadmap

- [x] Day 1: explore the data
- [x] Day 2: smooth out slow wobbles and spikes
- [ ] Day 3: search each star for repeating dips
- [ ] Day 4: train a simple first model
- [ ] Day 5: study the planets it misses and its false alarms
- [ ] Day 6: add automatic tests
- [ ] Day 7: prepare the data for a neural network
- [ ] Day 8: train a small neural network
- [ ] Day 9: compare the models and pick one
- [ ] Day 10: open the test set, once, for the final score
- [ ] Day 11: download a new star with Lightkurve
- [ ] Day 12: run the model on new stars
- [ ] Day 13: build a small interactive demo
- [ ] Day 14: write up the results and limits

## Run it

```bash
pip install -r requirements.txt
```

Download the [Kepler labelled time series data](https://www.kaggle.com/datasets/keplersmachines/kepler-labelled-time-series-data) from Kaggle, put `exoTrain.csv` and `exoTest.csv` in a folder named `data`, then:

```bash
cd notebooks
jupyter notebook
```
