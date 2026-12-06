# AI use disclosure — ChatGPT (OpenAI)
Actual user requests: “ok, do not use Plotly , but use all the things you just mentioned” (formatting normalized); “oh, we need to add more interavtive feature, like sound, music or something like that”; “is there another better way to visualize the data? innchinese”; “ok great, add suitable sound to my part”. The user identified Supporting Chart 1 and requested the bubble chart with drill-down direction. AI helped implement data processing, bubble and detail charts, Streamlit controls, browser preview, original sound synthesis, Figma-importable design, and prose. Section-specific descriptions in the notebook summarize this assistance; they are not verbatim prompts. Previous provisional mapping is retained for team review. References below are relevant technical documentation, not a claim that every page was consulted during code generation.

- Dataset: https://chinatea.house/dataset/
- Pandas: https://pandas.pydata.org/docs/reference/
- Vega-Lite circle marks: https://vega.github.io/vega-lite/docs/point.html
- Vega-Lite selection: https://vega.github.io/vega-lite/docs/selection.html
- Streamlit chart: https://docs.streamlit.io/develop/api-reference/charts/st.vega_lite_chart
- Streamlit audio: https://docs.streamlit.io/develop/api-reference/media/st.audio
- Python wave: https://docs.python.org/3/library/wave.html
- Web Audio API: https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API
- Assignment: IS 445 FP3.1 instructions supplied by user.

Review code, grouping, visual accuracy, audio levels, accessibility, and integration before submission. No external music is used.

## Spoken-label accessibility update
Actual user prompt: “I want to add sound effect once I click on any bubbles:” (with screenshot), followed by “a sound that say the category name so that blind people can know”. AI assistance: created a local Streamlit component using the existing Vega-Lite bubble specification, generated English speech WAV files with eSpeak for each family name and its distinct tea count and percentage, connected speech to direct bubble/menu selection, and added a keyboard menu, live text status, replay, stop and volume controls. Audio is opt-in. No new visualization library or external voice recording is used. Relevant documentation: https://docs.streamlit.io/develop/concepts/custom-components/components-v1/intro ; https://docs.streamlit.io/develop/api-reference/custom-components/st.components.v1.declare_component ; https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play . Browser and screen-reader testing remains necessary.

## Human-recorded narration update
Actual user prompt: “ok, create the new one usung these files” (with ZIP containing 11 M4A recordings). AI assistance: mapped filenames to the ten existing flavor categories, converted the author's recordings to mono WAV and adjusted loudness, connected click/menu and instruction buttons to the local recordings, and updated preview and documentation. Voice recordings are user-supplied, not AI-generated. Earlier eSpeak narration has been replaced. References: https://ffmpeg.org/ffmpeg-filters.html#loudnorm ; https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play ; existing project dataset and computed family counts. References are supporting documentation.


### Layout repair — AI assistance
- Actual user prompt: “why is it all blank here” (with screenshot).
- AI assistance: changed custom component iframe sizing to measure a dedicated content wrapper, deduplicate height updates and avoid viewport-based growth. No data or audio changes.
- Reference: https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect and https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver (reference documentation).

## Editorial design revision
- Actual user prompt: “install heydamir/unslop, help me fix the website design,”.
- AI assistance: reviewed the provided app code; redesigned typography, spacing, chart labels, voice controls, and preference display; removed the previously requested synthesized-sound section from the app. Existing human recordings, data and matching logic retained.
- Design reference: [Unslop by Damir Sokolovsky (@heydamir)](https://github.com/heydamir/unslop), CC BY 4.0. The source guide was read online; installation was blocked by network restrictions. No external skill scripts were executed.
- Testing: see README for environment limitations.
