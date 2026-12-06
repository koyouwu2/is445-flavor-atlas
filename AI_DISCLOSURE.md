# AI Use and Development Disclosure

**Project:** You're My Cup of Tea — Find Your Perfect Match  
**Course:** IS 445 — Data Visualization  
**Component:** Interactive Flavor Atlas  
**AI Tool:** ChatGPT (OpenAI)

## 1. Overview

ChatGPT was used as an assistive tool throughout the development of the Interactive Flavor Atlas. Its contributions included technical implementation, data preparation, visualization development, accessibility features, interface design, debugging, and documentation.

The project direction, visualization concept, design preferences, and feature requirements were established by the student. AI-generated suggestions and code were incorporated through an iterative development process involving student feedback and revision.

The visualization uses Vega-Lite rather than Plotly to remain aligned with the visualization technologies covered in the course.

## 2. Scope of AI Assistance

AI assistance contributed to the following areas:

| Development Area | Description of AI Assistance |
|---|---|
| Data preparation | Flavor-note normalization, category mapping, aggregation, and distinct tea counts. |
| Data visualization | Development of the proportional bubble chart and linked horizontal bar chart. |
| Interactive functionality | Flavor selection, drill-down interactions, preference management, and Streamlit session state. |
| Accessibility | Optional spoken narration, keyboard-accessible selection, written status updates, and audio playback controls. |
| Interface design | Typography, color palette, spacing, responsive layout, and visual hierarchy. |
| Technical troubleshooting | Component sizing, chart rendering, file organization, and deployment guidance. |
| Documentation | Code explanations, methodological descriptions, data interpretation, and AI-use documentation. |

## 3. Development History and Representative Prompts

The following excerpts are actual prompts submitted during the development process. Original wording is retained where possible, with minor formatting normalization.

### 3.1 Visualization Development

**Representative prompts:**

- “ok, do not use Plotly, but use all the things you just mentioned”
- “is there another better way to visualize the data? innchinese”
- “oh, we need to add more interavtive feature, like sound, music or something like that”
- “ok great, add suitable sound to my part”

**AI assistance:** Implemented data-processing functions, proportional bubble marks, linked detail charts, Streamlit controls, browser previews, and preliminary interface designs. Early development also explored synthesized audio and Figma-compatible design assets.

The student selected the interactive bubble chart with drill-down functionality as the primary direction for Supporting Chart 1.

### 3.2 Accessibility and Spoken Feedback

**Representative prompts:**

- “I want to add sound effect once I click on any bubbles”
- “a sound that say the category name so that blind people can know”

**AI assistance:** Developed a custom Streamlit component that connects flavor selection to optional spoken feedback. The component also incorporates a keyboard-accessible selection menu, live text status, replay, stop, and volume controls.

The initial prototype used synthesized speech generated through eSpeak. This implementation was subsequently replaced with human-recorded narration.

### 3.3 Human-Recorded Narration

**Representative prompt:**

- “ok, create the new one usung these files”

**AI assistance:** Processed eleven student-supplied M4A recordings, converted them to mono WAV files, adjusted audio loudness, mapped recordings to the corresponding flavor families, and integrated playback into the interactive component.

All narration used in the revised application was recorded by the student. The final narration is not AI-generated. Audio playback is optional and initiated through user interaction. No external music is used in the revised application.

### 3.4 Technical Troubleshooting

**Representative prompt:**

- “why is it all blank here”

**AI assistance:** Revised the custom component's iframe-sizing mechanism to measure the content container, prevent redundant height updates, and avoid viewport-related resizing issues.

Additional AI assistance supported Python debugging, indentation correction, chart background consistency, GitHub file organization, and Streamlit deployment.

### 3.5 Visual Design and User Experience

**Representative prompt:**

- “install heydamir/unslop, help me fix the website design”

**AI assistance:** Supported an editorial-style redesign through improvements to typography, spacing, chart labels, color consistency, interface controls, and preference displays. The previously explored synthesized-sound section was removed while retaining human-recorded narration and the existing data-processing logic.

The Unslop design guide by Damir Sokolovsky was reviewed as a design reference. Installation was unavailable due to network restrictions, and no external skill scripts were executed.

Subsequent revisions included improved data storytelling, clearer public-facing language, visualization design justification, and direct source-code citations.

## 4. Human Contributions

The student's contributions included:

- Establishing the visualization concept and interaction requirements.
- Selecting the visual direction, color palette, typography, and layout.
- Providing design references and iterative feedback.
- Recording original spoken narration for all ten flavor families and the introductory instructions.
- Revising and maintaining the application files.
- Managing the GitHub repository and Streamlit deployment.
- Preparing the visualization for integration with the group's final project.

The Flavor Atlas represents a collaborative human–AI development process rather than an independently generated AI deliverable.

## 5. Data Integrity and Limitations

The application uses the China Tea House dataset as its primary data source. Flavor families are project-specific groupings and should not be interpreted as an established sensory classification system.

The visualization counts distinct tea records rather than measured flavor intensity. Individual teas may belong to multiple flavor families; therefore, category percentages do not necessarily sum to 100%.

AI-assisted implementation does not guarantee analytical accuracy, accessibility compliance, or technical reliability. Data transformations, category mappings, visualization encodings, audio playback, and application functionality require human review. Full browser and screen-reader testing remains necessary.

Section-specific AI-use descriptions in the accompanying notebook summarize development activities and should not be interpreted as verbatim prompts.

## 6. Technical and Design References

The following resources provide relevant technical and design context for the implementation. Their inclusion does not imply that every resource was directly consulted during each AI-assisted development step.

### Dataset

- China Tea House. [Chinese Tea Dataset](https://chinatea.house/dataset/).

### Data Processing and Visualization

- Pandas. [API Reference](https://pandas.pydata.org/docs/reference/).
- Vega-Lite. [Point and Circle Marks](https://vega.github.io/vega-lite/docs/point.html).
- Vega-Lite. [Interactive Selections](https://vega.github.io/vega-lite/docs/selection.html).
- Streamlit. [Vega-Lite Chart Documentation](https://docs.streamlit.io/develop/api-reference/charts/st.vega_lite_chart).

### Accessibility and Audio Implementation

- Streamlit. [Custom Components](https://docs.streamlit.io/develop/concepts/custom-components/components-v1/intro).
- Streamlit. [Component Declaration](https://docs.streamlit.io/develop/api-reference/custom-components/st.components.v1.declare_component).
- Streamlit. [Audio Documentation](https://docs.streamlit.io/develop/api-reference/media/st.audio).
- Mozilla Developer Network. [HTMLMediaElement.play()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play).
- Mozilla Developer Network. [Web Audio API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Audio_API).
- Python. [Wave Module](https://docs.python.org/3/library/wave.html).
- FFmpeg. [Audio Loudness Normalization](https://ffmpeg.org/ffmpeg-filters.html#loudnorm).

### Interface Design and Technical Development

- Mozilla Developer Network. [Element.getBoundingClientRect()](https://developer.mozilla.org/en-US/docs/Web/API/Element/getBoundingClientRect).
- Mozilla Developer Network. [ResizeObserver](https://developer.mozilla.org/en-US/docs/Web/API/ResizeObserver).
- Sokolovsky, D. [Unslop Design Guide](https://github.com/heydamir/unslop). CC BY 4.0.

### Course Materials

- IS 445. Final Project Part 3.1 — Viz for the Public. Course assignment instructions and grading rubric.

## 7. Responsibility Statement

The student remains responsible for reviewing the accuracy, originality, functionality, and appropriate attribution of all submitted materials, including AI-assisted code and written content. AI assistance is disclosed to maintain academic transparency and document the development process.

