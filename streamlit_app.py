"""
Burning River 50M 6-Week Race Plan
Python/Streamlit version of the original React JSX app.

Run with:
    streamlit run burning_river_plan.py
"""

from __future__ import annotations

import streamlit as st


WEEKS = [
    {
        "number": 1,
        "dates": "June 13–19",
        "title": "Rebuild",
        "focus": "Recover from June race block. Get back on trail. Nutrition practice starts now.",
        "total_miles": "38–42 mi",
        "long_run": "10 mi",
        "days": [
            {"day": "SAT 6/13", "type": "long", "label": "Trail Run", "miles": "10 mi", "detail": "13:00/mi, hike every uphill intentionally. Eat every 30 min — this is your first nutrition practice session. No watches, no pace pressure."},
            {"day": "SUN 6/14", "type": "easy", "label": "Easy Jog + Walk", "miles": "5 mi", "detail": "Road or trail, conversational pace. Flush the legs from Saturday."},
            {"day": "MON 6/15", "type": "rest", "label": "Rest", "miles": "", "detail": "Walk only. Let the legs absorb the weekend."},
            {"day": "TUE 6/16", "type": "quality", "label": "Sole Train — Modified", "miles": "8 mi", "detail": "Skip the track. Rolling terrain instead. Do 3×10 min at goal trail race effort (~11:30/mi). This is the pace you need to hold for 50 miles — get comfortable with it."},
            {"day": "WED 6/17", "type": "easy", "label": "Easy Road Run", "miles": "5 mi", "detail": "Flat, easy, conversational. Under 10:00/mi. Recovery day."},
            {"day": "THU 6/18", "type": "hills", "label": "Hill Run", "miles": "8–10 mi", "detail": "400–500 ft gain. Intentionally power hike every pitch over 10% grade. Build the habit now — this is your weapon at Burning River."},
            {"day": "FRI 6/19", "type": "rest", "label": "Rest", "miles": "", "detail": "Walk only. Prep for the first real long run weekend."},
        ],
    },
    {
        "number": 2,
        "dates": "June 20–26",
        "title": "First Back-to-Back",
        "focus": "Introduce the B2B concept. 20+ mile long run. Full nutrition protocol.",
        "total_miles": "48–54 mi",
        "long_run": "20–22 mi",
        "days": [
            {"day": "SAT 6/21", "type": "long", "label": "Long Trail Run", "miles": "20–22 mi", "detail": "First half at 13:00/mi, push to 12:00/mi for miles 12–20 if feeling good. Full nutrition protocol: 200–250 cal/hr, eat every 30 min no matter what. This is a race simulation, not a jog."},
            {"day": "SUN 6/22", "type": "b2b", "label": "Back-to-Back Run", "miles": "8–10 mi", "detail": "The most important run of the week. Easy trail, 13:00+/mi. Your legs will feel rough — that's the point. This teaches your body to move when it doesn't want to."},
            {"day": "MON 6/23", "type": "rest", "label": "Rest", "miles": "", "detail": "You earned it. Walk and recover."},
            {"day": "TUE 6/24", "type": "hills", "label": "Sole Train Hill Run", "miles": "8–10 mi", "detail": "500–600 ft gain. Focus on power hiking form on the climbs — upright posture, hands on knees, short fast steps. This is peak hill training week."},
            {"day": "WED 6/25", "type": "easy", "label": "Easy Run", "miles": "5 mi", "detail": "Road, flat, recovery pace. Nothing to prove today."},
            {"day": "THU 6/26", "type": "quality", "label": "Moderate + Race Effort", "miles": "7 mi", "detail": "Easy for 4 miles, then last 3 miles at goal race pace (11:30/mi trail). Get comfortable with how this feels in your legs mid-week."},
            {"day": "FRI 6/27", "type": "rest", "label": "Rest", "miles": "", "detail": "Full rest before peak week."},
        ],
    },
    {
        "number": 3,
        "dates": "June 28–July 4",
        "title": "Peak Week",
        "focus": "The race-defining week. Biggest long run. Full race simulation.",
        "total_miles": "55–62 mi",
        "long_run": "26–28 mi",
        "key_workout": True,
        "days": [
            {"day": "SAT 6/28", "type": "long", "label": "PEAK LONG RUN ⚡", "miles": "26–28 mi", "detail": "Your most important training day. Full race simulation — carry your race nutrition, set aid station drop bags if possible. Power hike ALL uphills. Push miles 20–26 to simulate late-race demands. Target 12:00–13:00/mi overall. If you blow up here in training, you learn more than if you cruise it."},
            {"day": "SUN 6/29", "type": "b2b", "label": "Back-to-Back Run", "miles": "10–12 mi", "detail": "This is your second most important workout. Easy trail, walk whatever you need. You are simulating what miles 35–50 feel like on race day. This is supposed to hurt a little."},
            {"day": "MON 6/30", "type": "rest", "label": "Rest", "miles": "", "detail": "Full rest. You've earned it. Eat well, sleep well."},
            {"day": "TUE 7/1", "type": "easy", "label": "Sole Train — Easy", "miles": "6–8 mi", "detail": "Recovery pace only. Show up for the social element but do NOT run hard after last weekend. 13:00/mi is appropriate here."},
            {"day": "WED 7/2", "type": "easy", "label": "Easy Run", "miles": "5–6 mi", "detail": "Flat and easy. Legs still recovering from the big weekend."},
            {"day": "THU 7/3", "type": "easy", "label": "Easy Run", "miles": "6 mi", "detail": "Easy trail or road. Start feeling the legs come back."},
            {"day": "FRI 7/4", "type": "easy", "label": "Optional Holiday Run", "miles": "3–4 mi", "detail": "Keep it social. July 4th run with friends is fine — easy pace only. Don't race anyone."},
        ],
    },
    {
        "number": 4,
        "dates": "July 5–11",
        "title": "Maintain & Begin Descent",
        "focus": "Absorb peak week. Last hard workout. Volume starts coming down.",
        "total_miles": "42–48 mi",
        "long_run": "18–20 mi",
        "days": [
            {"day": "SAT 7/5", "type": "long", "label": "Long Trail Run", "miles": "18–20 mi", "detail": "Should feel easier than Week 3. Stick to 12:00–12:30/mi. If it doesn't feel easier, cut to 16 miles — your body is telling you something. Last long back-to-back is optional this week."},
            {"day": "SUN 7/6", "type": "b2b", "label": "Optional B2B", "miles": "6–8 mi", "detail": "Easy run or walk. Listen to your body — if the legs aren't there, flip this to a walk. The big work is done."},
            {"day": "MON 7/7", "type": "rest", "label": "Rest", "miles": "", "detail": "Full rest. Taper begins mentally this week."},
            {"day": "TUE 7/8", "type": "hills", "label": "Sole Train — LAST HARD HILLS", "miles": "8–10 mi", "detail": "400–500 ft gain. This is your final quality hill session before the race. Run it well and finish knowing you've put in the work."},
            {"day": "WED 7/9", "type": "easy", "label": "Easy Run", "miles": "5–6 mi", "detail": "Road, easy, no pressure."},
            {"day": "THU 7/10", "type": "easy", "label": "Easy Run", "miles": "5 mi", "detail": "Short and easy. Start feeling sharp."},
            {"day": "FRI 7/11", "type": "rest", "label": "Rest", "miles": "", "detail": "Rest and recover heading into taper."},
        ],
    },
    {
        "number": 5,
        "dates": "July 12–18",
        "title": "Taper",
        "focus": "Trust the training. Volume drops hard. Keep sharpness, not fitness.",
        "total_miles": "28–32 mi",
        "long_run": "12–14 mi",
        "days": [
            {"day": "SAT 7/12", "type": "long", "label": "Last Long Run", "miles": "12–14 mi", "detail": "Easy trail. This is your final long run before the race — make it comfortable, not hard. Confirm your nutrition plan works. Think about what you'll wear, carry, and eat on race day."},
            {"day": "SUN 7/13", "type": "easy", "label": "Easy Run", "miles": "5 mi", "detail": "Road, easy, comfortable."},
            {"day": "MON 7/14", "type": "rest", "label": "Rest", "miles": "", "detail": "Full rest. The hay is in the barn."},
            {"day": "TUE 7/15", "type": "quality", "label": "Sole Train Easy + Strides", "miles": "6 mi", "detail": "Easy 5 miles, then 4–6 × 20-second strides (relaxed, not sprinting). Skip the workout. This keeps your legs feeling sharp without adding fatigue."},
            {"day": "WED 7/16", "type": "easy", "label": "Easy Run", "miles": "4 mi", "detail": "Short, flat, easy. Just keep the legs moving."},
            {"day": "THU 7/17", "type": "easy", "label": "Easy Run", "miles": "4 mi", "detail": "Same as Wednesday. Feel good, feel ready."},
            {"day": "FRI 7/18", "type": "rest", "label": "Rest", "miles": "", "detail": "Full rest. Finalize drop bags and gear tonight."},
        ],
    },
    {
        "number": 6,
        "dates": "July 19–25",
        "title": "Race Week",
        "focus": "Stay fresh. Light legs. Execute the plan.",
        "total_miles": "10–12 mi + Race",
        "long_run": "Race Day",
        "days": [
            {"day": "SAT 7/19", "type": "easy", "label": "Shakeout + Strides", "miles": "4–5 mi", "detail": "Easy run + 4 strides (20 sec, relaxed pace). Confirm your shoes and gear feel right. Nothing new on race day — wear what you've trained in."},
            {"day": "SUN 7/20", "type": "easy", "label": "Easy Walk/Jog", "miles": "3–4 mi", "detail": "Walk is fine. Just move. Drink water all day."},
            {"day": "MON 7/21", "type": "easy", "label": "Easy Jog", "miles": "20–25 min", "detail": "Keep it simple. Legs should feel springy now."},
            {"day": "TUE 7/22", "type": "easy", "label": "Easy + Strides", "miles": "20 min", "detail": "Easy jog + 4 strides. Skip Sole Train group tonight — not the time to race your crew."},
            {"day": "WED 7/23", "type": "rest", "label": "Walk Only", "miles": "", "detail": "Walk 20–30 min. Pack drop bags. Eat well. Sleep early."},
            {"day": "THU 7/24", "type": "easy", "label": "Shakeout Jog", "miles": "10–15 min", "detail": "Light jog + 4 strides. Lay out all your gear tonight. Sleep by 8 PM if you can — 4:00 AM wake-up for 5:30 start."},
            {"day": "FRI 7/25", "type": "race", "label": "RACE DAY 🔥", "miles": "50 mi", "detail": "5:30 AM start. Go out conservative — first 10 miles should feel embarrassingly easy. Eat every 30 min. Hike the uphills. Your road speed is the weapon on the flat towpath sections. Sub-9:50 is the goal."},
        ],
    },
]

TYPE_CONFIG = {
    "long": {"color": "#F59E0B", "bg": "#78350F", "label": "LONG RUN"},
    "b2b": {"color": "#A855F7", "bg": "#3B0764", "label": "BACK-TO-BACK"},
    "hills": {"color": "#EF4444", "bg": "#7F1D1D", "label": "HILLS"},
    "quality": {"color": "#F97316", "bg": "#7C2D12", "label": "QUALITY"},
    "easy": {"color": "#22C55E", "bg": "#14532D", "label": "EASY"},
    "rest": {"color": "#6B7280", "bg": "#1F2937", "label": "REST"},
    "race": {"color": "#FBBF24", "bg": "#92400E", "label": "RACE"},
}

RACE_DAY_RULES = [
    ("Miles 1–10", "Embarrassingly easy. Resist your road speed instincts."),
    ("Nutrition", "200–250 cal/hr. Every 30 min. Don't wait until hungry."),
    ("Uphills", "Power hike everything. It's faster over 50 miles."),
    ("Towpath sections", "This is where your 1:37 HM engine pays off. Open up."),
    ("Miles 30–40", "Where first ultras are won or lost. Stay patient."),
]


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
