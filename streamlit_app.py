"""
Burning River 50M 6-Week Race Plan
Python/Streamlit version of the original React JSX app.

Run with:
    streamlit run burning_river_plan.py
"""

from __future__ import annotations

import streamlit as st

from plan_data import RACE_DAY_RULES, TYPE_CONFIG, WEEKS


def inject_css() -> None:
    st.markdown(
        """
        <style>
        .stApp {
            background: #0D1117;
            color: #E5E7EB;
        }
        [data-testid="stHeader"] {
            background: rgba(13, 17, 23, 0.85);
        }
        .hero {
            background: linear-gradient(135deg, #1C0A00 0%, #0D1117 60%);
            border-bottom: 1px solid #1F2937;
            padding: 20px 16px 16px;
            border-radius: 12px;
            margin-bottom: 12px;
        }
        .eyebrow {
            font-size: 11px;
            letter-spacing: 0.15em;
            color: #F97316;
            font-weight: 700;
            text-transform: uppercase;
        }
        .hero-title {
            font-size: 28px;
            font-weight: 800;
            line-height: 1.1;
            margin: 4px 0;
            color: #F9FAFB;
        }
        .hero-subtitle {
            font-size: 13px;
            color: #9CA3AF;
        }
        .week-card, .rules-card {
            background: #111827;
            border: 1px solid #1F2937;
            border-radius: 12px;
            padding: 16px;
            margin: 12px 0;
        }
        .focus-box {
            font-size: 13px;
            color: #D1D5DB;
            background: #1F2937;
            border-radius: 8px;
            padding: 10px 12px;
            line-height: 1.5;
            border-left: 3px solid #F97316;
            margin-top: 10px;
        }
        .day-card {
            background: #161B22;
            border: 1px solid #1F2937;
            border-radius: 10px;
            padding: 12px 14px;
            margin-bottom: 8px;
        }
        .day-row {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .day-date {
            font-size: 10px;
            font-weight: 700;
            color: #6B7280;
            letter-spacing: 0.08em;
            min-width: 58px;
        }
        .badge {
            font-size: 9px;
            font-weight: 700;
            border-radius: 4px;
            padding: 3px 7px;
            letter-spacing: 0.08em;
            min-width: 78px;
            text-align: center;
        }
        .day-label {
            flex: 1;
            font-size: 14px;
            font-weight: 700;
            color: #F9FAFB;
        }
        .day-miles {
            font-size: 13px;
            font-weight: 800;
            min-width: 50px;
            text-align: right;
        }
        .detail {
            margin-top: 10px;
            padding-top: 10px;
            border-top: 1px solid #374151;
            font-size: 13px;
            color: #D1D5DB;
            line-height: 1.6;
        }
        .rule-title {
            font-weight: 800;
            color: #F9FAFB;
        }
        .rule-text {
            color: #9CA3AF;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">Burning River 50M · July 25</div>
            <div class="hero-title">6-Week Race Plan</div>
            <div class="hero-subtitle">Target: Top 3 AG (sub-9:50) · 30–34 Men</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_week_selector() -> dict:
    labels = [f"WK {week['number']}" for week in WEEKS]
    selected = st.radio("Select week", labels, horizontal=True, label_visibility="collapsed")
    return WEEKS[labels.index(selected)]


def render_week_summary(week: dict) -> None:
    st.markdown(
        f"""
        <div class="week-card">
            <div style="display:flex; justify-content:space-between; gap:16px; align-items:flex-start;">
                <div>
                    <div style="font-size:20px; font-weight:800; color:#F9FAFB;">Week {week['number']}: {week['title']}</div>
                    <div style="font-size:12px; color:#9CA3AF; margin-top:2px;">{week['dates']}</div>
                </div>
                <div style="text-align:right;">
                    <div style="font-size:11px; color:#6B7280; text-transform:uppercase; letter-spacing:0.1em;">Weekly</div>
                    <div style="font-size:16px; font-weight:800; color:#F97316;">{week['total_miles']}</div>
                </div>
            </div>
            <div class="focus-box">{week['focus']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_day(day: dict) -> None:
    config = TYPE_CONFIG[day["type"]]
    miles = day["miles"] or "—"
    miles_color = config["color"] if day["miles"] else "#374151"
    label_color = "#FBBF24" if day["type"] == "race" else "#F9FAFB"

    st.markdown(
        f"""
        <div class="day-card" style="border-color:{config['color']}55;">
            <div class="day-row">
                <div class="day-date">{day['day']}</div>
                <div class="badge" style="color:{config['color']}; background:{config['bg']};">{config['label']}</div>
                <div class="day-label" style="color:{label_color};">{day['label']}</div>
                <div class="day-miles" style="color:{miles_color};">{miles}</div>
            </div>
            <div class="detail">{day['detail']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_rules() -> None:
    items = "".join(
        f"<p><span class='rule-title'>{title}: </span><span class='rule-text'>{text}</span></p>"
        for title, text in RACE_DAY_RULES
    )
    st.markdown(
        f"""
        <div class="rules-card">
            <div class="eyebrow" style="margin-bottom:10px;">Race Day Rules</div>
            {items}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_legend() -> None:
    legend = " ".join(
        f"<span style='display:inline-flex; align-items:center; gap:5px; margin-right:12px; color:#9CA3AF; font-size:11px;'>"
        f"<span style='width:8px; height:8px; border-radius:2px; background:{cfg['color']}; display:inline-block;'></span>"
        f"{cfg['label']}</span>"
        for key, cfg in TYPE_CONFIG.items()
        if key != "race"
    )
    st.markdown(legend, unsafe_allow_html=True)


def main() -> None:
    st.set_page_config(page_title="Burning River 50M Plan", page_icon="🔥", layout="centered")
    inject_css()
    render_header()
    week = render_week_selector()
    render_week_summary(week)

    for day in week["days"]:
        render_day(day)

    render_rules()
    render_legend()


if __name__ == "__main__":
    main()
