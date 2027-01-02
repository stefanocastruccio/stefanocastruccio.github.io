# Spatio-Temporal Statistics Group website

- Edit text in `src/page.html`, colors and layout in `src/style.css`, animations in `src/site.js`.
- Run `python3 build.py` to rebuild `index.html`, the only file the site needs. Commit it together with the change in `src/`.

## Adding a talk or an award

1. Add a line to the right list in `src/page.html` (Presentations or Awards), copying the one above it.
2. In-person talk: in `src/places.json`, add the year to that city's list, or add a new city as `["City, Country", latitude, longitude, [year]]`.
3. Online talk: add an entry to `src/online.json`. It then shows in the list behind the satellite.
4. For a new calendar year, change `2026` to that year in the `myear` slider and `myl` label in `src/page.html`, and in the presentation map part of `src/site.js`.
5. Run `python3 build.py`.

## Where things are

The opening is the dot swarm in `src/site.js` ("Opening: one swarm of dots"). Each scene holds its own title, sentence and link.

News is at the top of `src/page.html`; the bio and positions are on the Group page there.

The wind farm map (Research, Wind energy) uses `src/saudi.json`: Global Wind Atlas mean speed and Weibull shape at 100 m, and
hourly ERA5 wind at 100 m for 2023 from Open-Meteo. The scripts that made it are in `data-tools/`. Keep the source line under the chart.

The air quality map uses `src/sf.json` (outline and streets from DataSF, packed by `data-tools/sf.py`). Its pollution is simulated.

The opening's street scene uses `src/streets.json`, packed by `data-tools/streets.py`.

The scripts in `data-tools/` are only needed to rebuild the data files. Run them from this folder. They read downloads from `raw-data/`,
which is not kept here: DataSF neighborhoods and streets, Global Wind Atlas rasters, and a Saudi Arabia border file.

## Visitor statistics

The site counts visits with GoatCounter, without cookies: https://stefanocastruccio.goatcounter.com. The code is at the end of `src/site.js`.
