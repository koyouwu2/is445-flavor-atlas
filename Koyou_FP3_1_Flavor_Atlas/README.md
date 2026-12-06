# You're My Cup of Tea — Interactive Flavor Atlas
IS 445 FP3.1 · Supporting Chart 1 · Koyou Wu (koyouwu2)
Group: Wonyoung Kim (wk15), Manpreet Dhillon (mdhil2), Koyou Wu (koyouwu2).

## Run locally
Open the folder in VS Code. `python -m pip install -r requirements.txt`, then `python -m streamlit run app.py`. Open `Koyou_Flavor_Atlas.ipynb` to review the analysis and AI disclosures. Alternatively open `flavor_atlas_preview.html` in a browser (Internet required for Vega-Lite CDN; audio is local or synthesized). Regenerate the preview with `python build_preview.py`.

## Interaction
Click a bubble or select its family from the keyboard-accessible menu. See its notes, counts and percentages. Select notes and add them to preferences, or add the entire family. The preference list is editable. Search any note within the current family. The Streamlit module uses `render_flavor_atlas()` before the team's ranking chart; its return dictionary and session state expose `selected_flavor_keys`, `selected_flavor_notes`, `matching_tea_ids`. Discovery filtering is OR, not a compatibility score. The ranking developer should agree on this normalization and weighting. No Plotly.

## Sound
Default off. Enable sound controls and explicitly play a short synthesized chime. Pitch = 220 + 440 × (distinct matching teas / 136). Higher pitch means a more common descriptor, not more intense flavor. The family sequence plays from most to least common. Optional original water-like ambience is included, with no external recordings. The standalone preview has a stop button and volume slider; Streamlit uses native audio player controls. All audio information is available as numbers and text. Browser audio and Streamlit selection must be tested locally.

## Method and scope
Bubble area represents distinct tea counts. The detail chart uses a common zero-based count axis; no rare notes are omitted. Percentages use the entire catalog and may overlap. The 10 families and synonym map are provisional project-specific categories, not an official taxonomy. Source: https://chinatea.house/dataset/. See AI_DISCLOSURE.md. This is a contribution, not a completed team submission or a public deployment. Ranking chart and comparison heatmap are not included. The SVG is a static Figma-importable design, not a native Figma file.

## Recorded voice accessibility
Check **Enable spoken flavor labels** above the chart. Every bubble or keyboard-menu selection plays the corresponding recording by Koyou Wu. **Listen to instructions** plays the supplied introduction independently; **Read selected flavor aloud**, **Stop voice**, and **Voice volume** control playback. The newest selection interrupts the previous recording. No speech plays on load. A live text status and keyboard dropdown provide a non-audio path. The `spoken_bubbles/` folder contains the component, ten human-narrated WAV files, the introduction, and a family-to-recording manifest. Keep it with `app.py`. The audio is supplied by the author as M4A and converted locally to mono WAV with consistent loudness; no synthetic speech or external voice service is used. Counts and grouping are unchanged; re-record if the underlying numbers change. The standalone HTML preview uses the same recordings via relative paths; keep it in the project folder. Test audio and screen-reader operation in the deployment browser. Publication will make the recorded voice accessible to visitors; use only with the narrator's consent. Jupyter is optional for the app.


### Layout repair
The voice component reports its actual content height rather than the iframe viewport height. If you are updating an existing installation, replace `spoken_bubbles/index.html`, restart Streamlit and hard-refresh the page.

## Editorial redesign (current Streamlit version)
Run `python -m streamlit run app.py` from this folder. The app keeps the bubble chart, drill-down, keyboard alternative, recorded narration and ranking integration. The former “Listen to your taste” synthesized audio section was removed at the user's request; human-recorded narration remains. Older notebook, HTML preview and design SVG are retained as development history, not a preview of the redesigned app. The design reference is Unslop (Damir Sokolovsky, CC BY 4.0). GitHub clone was blocked in the execution environment. Python syntax, data and component logic were checked; the full Streamlit app must be run in your environment.
