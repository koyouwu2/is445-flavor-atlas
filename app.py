"""Supporting Chart 1 — the flavor atlas.

Vega-Lite only (no Plotly).
AI-assisted build; see AI_DISCLOSURE.md.
"""

import json

import streamlit as st
import streamlit.components.v1 as components

from flavor_atlas import (
    ROOT,
    COLORS,
    load_data,
    atlas_data,
    family_spec,
    detail_spec,
    matching_teas,
    selected_values
)


# Website color palette

PAPER = "#EAE5D6"
INK = "#302B23"
MUTED = "#6B6252"
LINE = "#C9C1AE"
ACCENT = "#514A37"
SECONDARY = "#D8D2BF"


# Human-recorded audio component

spoken_bubbles = components.declare_component(
    "atlas_spoken_bubbles",
    path=str(ROOT / "spoken_bubbles")
)


# 1. Interactive spoken bubble chart

def spoken_family_picker(families):

    """
    Render the spoken bubble chart and return
    the currently selected flavor family.
    """

    spec = family_spec(families)

    spec["background"] = "transparent"

    # One parameter controls the highlighted bubble
    # and the corresponding detail panel.

    circle = spec["layer"][0]

    circle.pop("params", None)

    spec["params"] = [
        {
            "name": "activeFamily",
            "value": "Floral"
        }
    ]

    circle["encoding"]["stroke"] = {
        "condition": {
            "test": "datum.family === activeFamily",
            "value": INK
        },
        "value": PAPER
    }

    # Load human-recorded audio information.

    recordings = json.loads(
        (
            ROOT
            / "spoken_bubbles"
            / "recording_manifest.json"
        ).read_text(encoding="utf-8")
    )

    rows = []

    for r in families.itertuples(index=False):

        rec = recordings[r.family]

        if (
            rec["tea_count"],
            rec["percent"]
        ) != (
            int(r.tea_count),
            float(r.percent)
        ):

            st.warning(
                "Catalog counts no longer match the recorded narration. "
                "Re-record or refresh the manifest before publishing."
            )

        rows.append(
            {
                "family": r.family,
                "tea_count": int(r.tea_count),
                "percent": float(r.percent),
                "audio": rec["audio"]
            }
        )

    selected = spoken_bubbles(
        spec=spec,
        rows=rows,
        initial="Floral",
        default="Floral",
        key="atlas_spoken_family_picker"
    )

    return (
        selected
        if selected in families["family"].tolist()
        else "Floral"
    )


# 2. Render the interactive flavor atlas

def render_flavor_atlas():

    """
    Supporting Chart 1.

    Call before the ranking chart.
    Returns the current flavor selections.
    """

    df, raw, notes = load_data()

    families, detail = atlas_data(df, notes)


    # Section 01 — Explore

    st.markdown(
        '<div class="section-rule">'
        '<span>01 / Explore</span>'
        '<span>Flavor atlas</span>'
        '</div>',
        unsafe_allow_html=True
    )

    st.header("What's your type?")

    st.write(
        "Tea can taste floral, fruity, roasted, or even woody. "
        "Select a circle to explore a flavor family and discover "
        "how often its individual notes appear in the catalog. "
        "Larger circles represent flavors found in more teas, "
        "not stronger flavors."
    )

    st.caption(
        f"{len(df)} teas · {len(families)} flavor families. "
        "Circle area represents distinct tea records, "
        "not flavor intensity."
    )


    # Two-column visualization layout

    left, right = st.columns(
        [1.08, 1],
        gap="large"
    )


    # Left column — Interactive bubble chart

    with left:

        family = spoken_family_picker(families)


    # Right column — Flavor detail chart

    with right:

        info = families.loc[
            families["family"].eq(family)
        ].iloc[0]

        st.markdown(
            '<div class="detail-kicker">'
            'Inside the family'
            '</div>',
            unsafe_allow_html=True
        )

        st.subheader(family)


        # Selected flavor statistics

        st.markdown(
            f'<div class="stat-line">'
            f'<strong>{int(info.tea_count)}</strong>'
            f'<span>'
            f'of {len(df)} teas<br>'
            f'{info.percent:.1f}% of the catalog'
            f'</span>'
            f'</div>',
            unsafe_allow_html=True
        )

        st.caption(
            "Select individual notes below "
            "to add them to your preferences."
        )


        # Search box removed.
        # Display all notes within the selected family.

        query = ""

        d = detail[
            detail["family"].eq(family)
            & detail["note"].str.contains(
                query.strip(),
                case=False,
                regex=False
            )
        ]


        # Interactive drill-down bar chart

        if d.empty:

            clicked_notes = []
            keyboard_notes = []

            st.info(
                "Nothing here matches that."
            )

        else:

            chart_spec = detail_spec(
                detail,
                family,
                query
            )

            chart_spec["background"] = "transparent"

            note_event = st.vega_lite_chart(
                spec=chart_spec,
                theme=None,
                key=f"atlas_notes_{family}_{query}",
                on_select="rerun",
                selection_mode="note_pick",
                use_container_width=True
            )

            clicked_notes = selected_values(
                note_event,
                "note_pick",
                "note"
            )


            # Keyboard-accessible note selection

            keyboard_notes = st.multiselect(
                "Select notes using the keyboard",
                d["note"].tolist(),
                key=f"atlas_notes_menu_{family}_{query}"
            )


        # Add the entire flavor family

        if st.button(
            "Add flavor family",
            key="atlas_add_family"
        ):

            st.session_state["atlas_preferences"] = sorted(
                set(
                    st.session_state.get(
                        "atlas_preferences",
                        []
                    )
                )
                | {f"family:{family}"}
            )


        # Combine chart and keyboard selections.

        chosen = sorted(
            set(clicked_notes + keyboard_notes)
        )


        # Add individual flavor notes

        if st.button(
            "Add selected notes",
            disabled=not chosen,
            key="atlas_add_notes"
        ):

            st.session_state["atlas_preferences"] = sorted(
                set(
                    st.session_state.get(
                        "atlas_preferences",
                        []
                    )
                )
                | {
                    f"note:{x}"
                    for x in chosen
                }
            )


    # Section 02 — Select

    st.markdown(
        '<div class="section-rule">'
        '<span>02 / Select</span>'
        '<span>Your preferences</span>'
        '</div>',
        unsafe_allow_html=True
    )

    st.subheader("Your flavor shortlist")


    # Available flavor families and individual notes

    all_keys = [
        f"family:{x}"
        for x in families["family"]
    ] + [
        f"note:{x}"
        for x in sorted(detail["note"].unique())
    ]


    # Save preferences between Streamlit reruns.

    if "atlas_preferences" not in st.session_state:

        st.session_state["atlas_preferences"] = []


    # Clear all preferences

    if st.button(
        "Clear preferences",
        key="atlas_clear"
    ):

        st.session_state["atlas_preferences"] = []


    # User's selected preferences

    keys = st.multiselect(
        "Your selections",
        all_keys,
        format_func=lambda x: (
            f"{x.split(':', 1)[1]} "
            f"({x.split(':', 1)[0]})"
        ),
        key="atlas_preferences"
    )


    # Find teas matching the selected preferences.

    matched, selected_notes = matching_teas(
        df,
        notes,
        keys
    )


    # Save information for the team ranking chart.
    # These variables are not displayed to the public.

    st.session_state["selected_flavor_keys"] = keys

    st.session_state["selected_flavor_notes"] = (
        selected_notes
    )

    st.session_state["matching_tea_ids"] = (
        matched["id"].tolist()
    )


    # Display different messages depending on
    # whether preferences have been selected.

    if keys:

        shortlist_label = "teas match at least one preference"

        shortlist_detail = (
            f"out of {len(df)} catalog records"
        )

    else:

        shortlist_label = "teas to explore"

        shortlist_detail = (
            "Select a flavor to start your shortlist"
        )


    # Display matching tea statistics.

    st.markdown(
        f'<div class="stat-line">'
        f'<strong>{len(matched)}</strong>'
        f'<span>'
        f'{shortlist_label}<br>'
        f'{shortlist_detail}'
        f'</span>'
        f'</div>',
        unsafe_allow_html=True
    )


    # Explain how the shortlist works.

    st.write(
        "Your shortlist is a starting point for discovery. "
        "Each tea is included if it contains at least one of "
        "your selected flavor preferences. "
        "A match does not measure flavor strength "
        "or predict how much you will enjoy a tea."
    )


    # Display matching tea records.

    with st.expander("See which teas"):

        st.dataframe(
            matched[
                [
                    "name_en",
                    "category",
                    "body",
                    "caffeine_level"
                ]
            ],
            hide_index=True,
            use_container_width=True
        )


    # Section 03 — Understand

    st.markdown(
        '<div class="section-rule">'
        '<span>03 / Understand</span>'
        '<span>About the data</span>'
        '</div>',
        unsafe_allow_html=True
    )

    st.subheader("What the catalog tells us")


    # Calculate flavor statistics dynamically.

    top = families.sort_values(
        "tea_count",
        ascending=False
    ).iloc[0]

    floral = families.loc[
        families["family"].eq("Floral")
    ].iloc[0]

    mineral = families.loc[
        families["family"].eq("Mineral & savory")
    ].iloc[0]


    # Data storytelling — paragraph 1

    st.write(
        f"{top['family']} is the most common flavor family, "
        f"appearing in {top['percent']:.1f}% of the teas "
        "in this catalog. "
        f"Floral notes appear in {floral['percent']:.1f}%, "
        "while mineral and savory notes appear in only "
        f"{mineral['percent']:.1f}%. "
        "If you want to try something less common in this "
        "collection, exploring a smaller circle is a "
        "good place to start."
    )


    # Data storytelling — paragraph 2

    st.write(
        "A single tea may have several flavor notes, "
        "such as floral and sweet, so the families overlap "
        "and their percentages do not add up to 100%. "
        "These numbers describe the teas in this "
        "particular catalog, not the popularity of "
        "flavors or all Chinese teas."
    )

    st.write(
        "We use a bubble chart to make flavor exploration "
        "more approachable and engaging. The area of each "
        "circle represents the number of teas in that flavor "
        "family, while distinct colors help readers differentiate "
        "the categories. The linked horizontal bar chart "
        "provides a more precise comparison of individual "
        "flavor notes within each family."
    )
    # Data methodology and limitations

    with st.expander(
        "How we grouped and counted notes"
    ):

        st.markdown(
            "- Notes are trimmed, lowercased, and "
            "collapsed across seven word-form variants.\n"

            "- The family grouping is our own, "
            "drafted for this project.\n"

            "- Bubbles and notes both count distinct "
            "tea IDs, so one tea can land in several places.\n"

            "- Some notes describe texture or overall "
            "character rather than a taste.\n"

            "- Caffeine levels are estimates, "
            "not measurements."
        )

        st.dataframe(
            detail,
            hide_index=True,
            use_container_width=True
        )


       # Dataset source and AI disclosure

    st.markdown(
        "**Data source:** "
        "[China Tea House](https://chinatea.house/dataset/)."
    )

    st.markdown(
        "**Visualizations:** Original visualizations created "
        "by our project team using Vega-Lite. "
        "[Visualization code]"
        "(https://github.com/koyouwu2/is445-FP3-Youre-My-Cup-of-Tea/blob/main/flavor_atlas.py) · "
        "[Streamlit source code]"
        "(https://github.com/koyouwu2/is445-FP3-Youre-My-Cup-of-Tea/blob/main/app.py)"
    )

    st.markdown(
        "**AI disclosure:** "
        "[AI assistance and references]"
        "(https://github.com/koyouwu2/is445-FP3-Youre-My-Cup-of-Tea/blob/main/AI_DISCLOSURE.md)"
    )


    # Return the user's preferences for team integration.

    return {
        "selected_flavor_keys": keys,
        "selected_flavor_notes": selected_notes,
        "matching_tea_ids": matched["id"].tolist()
    }


# 3. Main Streamlit application

if __name__ == "__main__":

    st.set_page_config(
        page_title="You're My Cup of Tea",
        layout="wide"
    )


    # Load the external CSS stylesheet.

    st.markdown(
        "<style>"
        + (ROOT / "style.css").read_text(
            encoding="utf-8"
        )
        + "</style>",
        unsafe_allow_html=True
    )


    # Additional color consistency.
    # Matches the warm beige editorial theme.

    st.markdown(
        f"""
        <style>

        :root {{
            color-scheme: light;
            --paper: {PAPER};
            --ink: {INK};
            --muted: {MUTED};
            --line: {LINE};
            --accent: {ACCENT};
            --secondary: {SECONDARY};
        }}

        .stApp {{
            background-color: {PAPER};
            color: {INK};
        }}

        [data-testid="stHeader"] {{
            background-color: {PAPER};
        }}

        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p {{
            color: {MUTED} !important;
            opacity: 1 !important;
        }}

        [data-testid="stVegaLiteChart"] {{
            background: transparent !important;
        }}

        iframe {{
            background: transparent !important;
        }}

        .section-rule {{
            border-color: {LINE} !important;
            color: {MUTED} !important;
        }}

        .detail-kicker {{
            color: {MUTED} !important;
        }}

        .stat-line strong {{
            color: {INK} !important;
        }}

        .stat-line span {{
            color: {MUTED} !important;
        }}

        .hero {{
            color: {INK} !important;
        }}

        .intro {{
            color: {MUTED} !important;
        }}

        .masthead {{
            color: {MUTED} !important;
            border-color: {LINE} !important;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )


    # Website masthead and main title

    st.markdown(
        '<div class="masthead">'
        '<span>IS 445 · Chinese tea catalog</span>'
        '<span>Find your perfect match</span>'
        '</div>'

        '<h1 class="hero">'
        'You’re my <em>cup of tea.</em>'
        '</h1>'

        '<p class="intro">'
        'Explore the flavors of Chinese tea, '
        'from familiar favorites to something unexpected.'
        '</p>',

        unsafe_allow_html=True
    )


    # Project team — names only

    st.caption(
        "Wonyoung Kim · Manpreet Dhillon · Koyou Wu"
    )


    # Render the flavor atlas.

    render_flavor_atlas()
