"""
NutriScan Pro — Professional Indian Food Nutrition Analyser
Streamlit UI with dark green theme
"""

from __future__ import annotations

import io
import json
import os
from datetime import date, datetime, timedelta

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from PIL import Image

import diet_advisor as da
import nutrition_analyzer as na
from indian_food_db import (
    INDIAN_FOOD_DB,
    all_categories,
    foods_in_category,
    search_foods,
)

# ── Page config (MUST be first Streamlit call) ─────────────────────────────
st.set_page_config(
    page_title="NutriScan Pro",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Dark green theme CSS ───────────────────────────────────────────────────
st.markdown("""
<style>
/* === Global dark background === */
html, body, [data-testid="stApp"] {
    background-color: #0d1117 !important;
    color: #e6edf3 !important;
}

/* === Sidebar === */
[data-testid="stSidebar"] {
    background-color: #161b22 !important;
    border-right: 1px solid #1e7a3c;
}
[data-testid="stSidebar"] * { color: #e6edf3 !important; }

/* === Card / block containers === */
[data-testid="stVerticalBlock"] > div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #161b22;
    border: 1px solid #21262d;
    border-radius: 10px;
    padding: 1rem;
}

/* === Headings === */
h1 { color: #2ea043 !important; }
h2, h3 { color: #3fb950 !important; }

/* === Tabs === */
[data-baseweb="tab-list"]         { background: #161b22; border-bottom: 2px solid #2ea043; }
[data-baseweb="tab"]              { color: #8b949e !important; }
[aria-selected="true"][data-baseweb="tab"] { color: #2ea043 !important; border-bottom: 2px solid #2ea043; }

/* === Buttons === */
button[kind="primary"], .stButton > button {
    background: linear-gradient(135deg, #1e7a3c, #2ea043) !important;
    border: none !important; color: white !important;
    border-radius: 8px !important; font-weight: 600 !important;
}
button[kind="primary"]:hover, .stButton > button:hover {
    background: linear-gradient(135deg, #2ea043, #3fb950) !important;
    transform: translateY(-1px);
}

/* === DataFrames / Tables === */
[data-testid="stDataFrame"] { border: 1px solid #21262d; border-radius: 8px; }
thead tr { background: #1e7a3c !important; color: white !important; }
tbody tr:nth-child(even) { background-color: #161b22 !important; }
tbody tr:nth-child(odd)  { background-color: #0d1117 !important; }

/* === Metrics === */
[data-testid="stMetric"]            { background: #161b22; border: 1px solid #21262d; border-radius: 10px; padding: 0.8rem; }
[data-testid="stMetricLabel"]       { color: #8b949e !important; }
[data-testid="stMetricValue"]       { color: #3fb950 !important; }

/* === Input widgets === */
input, textarea, .stTextInput > div > div > input {
    background: #21262d !important; color: #e6edf3 !important;
    border: 1px solid #30363d !important; border-radius: 8px !important;
}
select, .stSelectbox div { background: #21262d !important; color: #e6edf3 !important; }

/* === Progress bar === */
[data-testid="stProgressBar"] > div { background: #21262d; border-radius: 10px; }
[data-testid="stProgressBar"] > div > div {
    background: linear-gradient(90deg, #1e7a3c, #2ea043, #3fb950) !important;
    border-radius: 10px;
}

/* === Custom cards === */
.nutri-card {
    background: #161b22; border: 1px solid #21262d; border-radius: 12px;
    padding: 1rem 1.2rem; margin: 0.4rem 0;
}
.green-badge {
    background: #1e7a3c; color: white; padding: 3px 10px;
    border-radius: 20px; font-size: 0.78rem; font-weight: 700;
    display: inline-block;
}
.red-badge {
    background: #b91c1c; color: white; padding: 3px 10px;
    border-radius: 20px; font-size: 0.78rem; font-weight: 700;
    display: inline-block;
}
.amber-badge {
    background: #92400e; color: #fde68a; padding: 3px 10px;
    border-radius: 20px; font-size: 0.78rem; font-weight: 700;
    display: inline-block;
}
.section-header {
    color: #2ea043; font-size: 1rem; font-weight: 700;
    border-left: 3px solid #2ea043; padding-left: 0.6rem; margin: 0.8rem 0 0.4rem 0;
}
</style>
""", unsafe_allow_html=True)

# ── Persistent state helpers ───────────────────────────────────────────────
DATA_FILE = "nutriscan_data.json"


def _load() -> dict:
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"daily_goal": 2000, "logs": {}}


def _save(data: dict) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def today_key() -> str:
    return date.today().isoformat()


def add_entries(items: list[dict]) -> None:
    data = _load()
    key = today_key()
    if key not in data["logs"]:
        data["logs"][key] = []
    for item in items:
        entry = {**item, "id": datetime.now().isoformat(), "time": datetime.now().strftime("%H:%M")}
        data["logs"][key].append(entry)
    _save(data)


def get_today_log() -> list[dict]:
    return _load()["logs"].get(today_key(), [])


def delete_entry(entry_id: str) -> None:
    data = _load()
    key = today_key()
    if key in data["logs"]:
        data["logs"][key] = [e for e in data["logs"][key] if e["id"] != entry_id]
        _save(data)


def get_goal() -> int:
    return _load().get("daily_goal", 2000)


def set_goal(g: int) -> None:
    data = _load()
    data["daily_goal"] = g
    _save(data)


def week_summary() -> list[dict]:
    data = _load()
    result = []
    today = date.today()
    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        key = day.isoformat()
        entries = data["logs"].get(key, [])
        total = sum(e.get("calories", 0) for e in entries)
        result.append({
            "date": key,
            "label": day.strftime("%a\n%d %b"),
            "calories": total,
            "entries": len(entries),
        })
    return result


# ── Sidebar ─────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🥗 NutriScan Pro")
    st.markdown("*AI-Powered Indian Food Analyser*")
    st.markdown("---")

    goal = get_goal()
    new_goal = st.number_input("🎯 Daily Calorie Goal (kcal)", 500, 5000, goal, 50)
    if new_goal != goal:
        set_goal(new_goal)

    today_log = get_today_log()
    today_total = sum(e.get("calories", 0) for e in today_log)
    pct = min(today_total / new_goal, 1.0)

    st.markdown("---")
    st.markdown("### Today's Progress")
    st.progress(pct)

    remaining = new_goal - today_total
    col_a, col_b = st.columns(2)
    col_a.metric("Consumed", f"{today_total} kcal")
    col_b.metric("Remaining", f"{max(0, remaining)} kcal",
                 delta=f"-{abs(remaining)}" if remaining < 0 else None,
                 delta_color="inverse")

    if today_total > new_goal:
        st.error(f"⚠️ Over by {today_total - new_goal} kcal")
    else:
        st.success(f"✅ {remaining} kcal to go")

    st.markdown("---")
    # Mini today log
    if today_log:
        st.markdown("### Today's Items")
        for entry in reversed(today_log[-5:]):
            st.markdown(
                f"<div style='display:flex;justify-content:space-between;font-size:0.8rem;'>"
                f"<span>🕐{entry.get('time','')} {entry.get('name','')}</span>"
                f"<span class='green-badge'>{entry.get('calories',0)} kcal</span></div>",
                unsafe_allow_html=True,
            )
        if len(today_log) > 5:
            st.caption(f"+{len(today_log)-5} more items")

    st.markdown("---")
    st.caption("Powered by Claude claude-sonnet-4-5 🤖")

# ── Main area ───────────────────────────────────────────────────────────────
st.markdown("# 🥗 NutriScan Pro")
st.markdown("*Your AI-Powered Indian Food Nutrition Analyser & Diet Specialist*")

tab_scan, tab_chat, tab_browse, tab_log, tab_specialist, tab_weekly = st.tabs([
    "📸 Scan Food",
    "💬 Chat",
    "🔍 Browse DB",
    "📋 Daily Log",
    "👨‍⚕️ Diet Specialist",
    "📊 Weekly Report",
])

# ════════════════════════════════════════════════════════════════════════════
# Helper: render nutrition table + star ratings
# ════════════════════════════════════════════════════════════════════════════

def render_nutrition_table(items: list[dict]) -> None:
    """Display the exact required nutrition columns + star ratings."""
    if not items:
        st.info("No items to display.")
        return

    rows = []
    for item in items:
        stars, reason = da.star_rating(item)
        rows.append({
            "Food": item.get("name", "—"),
            "Quantity": item.get("quantity", "—"),
            "Serving Size": item.get("serving_size", "—"),
            "Calories": item.get("calories", 0),
            "Fat (g)": item.get("fat_g", 0),
            "Protein (g)": item.get("protein_g", 0),
            "Carbs (g)": item.get("carbs_g", 0),
            "Fiber (g)": item.get("fiber_g", 0),
            "Total Sugar (g)": item.get("sugar_g", 0),
            "Rating": da.stars_display(stars),
            "Why": reason,
        })

    df = pd.DataFrame(rows)
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        column_config={
            "Calories": st.column_config.NumberColumn(format="%d kcal"),
            "Fat (g)": st.column_config.NumberColumn(format="%.1f g"),
            "Protein (g)": st.column_config.NumberColumn(format="%.1f g"),
            "Carbs (g)": st.column_config.NumberColumn(format="%.1f g"),
            "Fiber (g)": st.column_config.NumberColumn(format="%.1f g"),
            "Total Sugar (g)": st.column_config.NumberColumn(format="%.1f g"),
            "Rating": st.column_config.TextColumn(width="small"),
        },
    )

    # Totals row
    total_cal = sum(r["Calories"] for r in rows)
    total_fat = sum(r["Fat (g)"] for r in rows)
    total_prot = sum(r["Protein (g)"] for r in rows)
    total_carbs = sum(r["Carbs (g)"] for r in rows)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🔥 Total Calories", f"{total_cal:.0f} kcal")
    c2.metric("🫙 Total Fat", f"{total_fat:.1f} g")
    c3.metric("💪 Total Protein", f"{total_prot:.1f} g")
    c4.metric("🌾 Total Carbs", f"{total_carbs:.1f} g")


def render_star_cards(items: list[dict]) -> None:
    """Render individual star-rating cards for each food item."""
    cols = st.columns(min(len(items), 3))
    for i, item in enumerate(items):
        stars, reason = da.star_rating(item)
        with cols[i % 3]:
            badge_class = "green-badge" if stars >= 4 else ("amber-badge" if stars == 3 else "red-badge")
            st.markdown(f"""
<div class="nutri-card">
  <div style="font-size:1.05rem;font-weight:700;margin-bottom:4px">{item.get('name','').title()}</div>
  <div style="font-size:1.6rem;margin:4px 0">{da.stars_display(stars)}</div>
  <div style="font-size:0.75rem;color:#8b949e">{reason}</div>
  <div style="margin-top:8px">
    <span class="{badge_class}">{item.get('calories',0):.0f} kcal</span>
    &nbsp;<span style="font-size:0.75rem;color:#8b949e">{item.get('quantity','')}</span>
  </div>
</div>""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════════════════════
# TAB 1 — Scan Food (photo / camera)
# ════════════════════════════════════════════════════════════════════════════
with tab_scan:
    st.header("📸 Scan Your Food")
    st.markdown("Upload a photo or use your camera to get instant nutrition analysis.")

    input_method = st.radio("Input method", ["📁 Upload photo", "📷 Camera capture"],
                            horizontal=True, label_visibility="collapsed")

    img_bytes = None
    mime_type = "image/jpeg"

    if input_method == "📁 Upload photo":
        uploaded = st.file_uploader("Choose a food photo",
                                    type=["jpg", "jpeg", "png", "webp"],
                                    label_visibility="collapsed")
        if uploaded:
            img_bytes = uploaded.read()
            ext = uploaded.name.rsplit(".", 1)[-1].lower()
            mime_type = f"image/{'jpeg' if ext == 'jpg' else ext}"
    else:
        camera_img = st.camera_input("📷 Take a photo of your food",
                                     label_visibility="collapsed")
        if camera_img:
            img_bytes = camera_img.read()
            mime_type = "image/jpeg"

    if img_bytes:
        col1, col2 = st.columns([1, 1])
        with col1:
            img = Image.open(io.BytesIO(img_bytes))
            st.image(img, caption="Your food photo", use_column_width=True)

        with col2:
            st.markdown("### Ready to analyse")
            st.markdown(f"Image size: `{img.width} × {img.height}` px")
            analyze_btn = st.button("🔬 Analyse with Claude Vision", type="primary",
                                    use_container_width=True)

        if analyze_btn:
            with st.spinner("Claude is analysing your food... "):
                try:
                    items = na.analyze_image(img_bytes, mime_type)
                    if items:
                        st.session_state["scan_items"] = items
                        st.success(f"✅ Detected {len(items)} food item(s)!")
                    else:
                        st.warning("Could not detect food. Try a clearer photo.")
                except ValueError as e:
                    st.error(f"Configuration error: {e}")
                except Exception as e:
                    st.error(f"Analysis failed: {e}")

        if "scan_items" in st.session_state:
            items = st.session_state["scan_items"]
            st.markdown("---")
            st.markdown("### 📊 Nutrition Analysis")
            render_nutrition_table(items)
            st.markdown("### ⭐ Food Ratings")
            render_star_cards(items)

            # Log button
            st.markdown("---")
            st.markdown("**Select items to add to today's log:**")
            selected = []
            for i, item in enumerate(items):
                if st.checkbox(f"{item['name'].title()} — {item['calories']:.0f} kcal",
                               value=True, key=f"scan_sel_{i}"):
                    selected.append(item)
            if selected and st.button("➕ Add selected to Daily Log", type="primary"):
                add_entries(selected)
                st.success(f"Added {len(selected)} item(s) to today's log!")
                del st.session_state["scan_items"]
                st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 2 — Chat (Hindi / English / Hinglish)
# ════════════════════════════════════════════════════════════════════════════
with tab_chat:
    st.header("💬 Food Chat")
    st.markdown("""
Type what you ate in **Hindi, English, or Hinglish** and get instant nutrition info.

> 💡 Try: *"aaj maine 2 roti, 1 katori dal aur chawal khaya"*
> or: *"I had chicken biryani and lassi for lunch"*
> or: *"teen samose khaye aur ek chai pi"*
""")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display chat history
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"],
                             avatar="🥗" if msg["role"] == "assistant" else "👤"):
            st.markdown(msg["content"])
            if msg.get("items"):
                render_nutrition_table(msg["items"])

    # Input
    user_input = st.chat_input("Aapne kya khaya? (What did you eat?)")

    if user_input:
        # Add user message
        st.session_state.chat_history.append({"role": "user", "content": user_input})
        with st.chat_message("user", avatar="👤"):
            st.markdown(user_input)

        # Claude analysis
        with st.chat_message("assistant", avatar="🥗"):
            with st.spinner("Analysing your food..."):
                try:
                    items = na.analyze_text(user_input)
                    total = sum(i.get("calories", 0) for i in items)
                    goal_val = get_goal()
                    goal_pct = round(total / goal_val * 100, 1) if goal_val else 0

                    summary = items[0].get("_meal_summary", "") if items else ""
                    reply = (
                        f"**Meal Summary:** {summary}\n\n"
                        f"🔥 **Total: {total:.0f} kcal** ({goal_pct}% of your {goal_val} kcal goal)"
                    )
                    st.markdown(reply)
                    if items:
                        render_nutrition_table(items)

                    # Save to chat history
                    st.session_state.chat_history.append({
                        "role": "assistant",
                        "content": reply,
                        "items": items,
                    })

                    # Offer to log
                    if st.button("➕ Add to Today's Log", type="primary",
                                 key=f"chat_log_{len(st.session_state.chat_history)}"):
                        add_entries(items)
                        st.success(f"Added {len(items)} item(s) to daily log!")
                        st.rerun()

                except ValueError as e:
                    err = f"⚠️ Config error: {e}"
                    st.error(err)
                    st.session_state.chat_history.append({"role": "assistant", "content": err})
                except Exception as e:
                    err = f"⚠️ Error: {e}"
                    st.error(err)
                    st.session_state.chat_history.append({"role": "assistant", "content": err})

        st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 3 — Browse Database
# ════════════════════════════════════════════════════════════════════════════
with tab_browse:
    st.header("🔍 Browse Indian Food Database")

    search_q = st.text_input("Search food", placeholder="Type: paneer, biryani, samosa...")

    if search_q:
        results = search_foods(search_q)
        if not results:
            st.info("No results. Try a different spelling.")
    else:
        cat = st.selectbox("Browse by category", all_categories())
        results = foods_in_category(cat) if cat else []

    if results:
        rows = []
        for item in results:
            stars, reason = da.star_rating(item)
            rows.append({
                "Food": item["name"].title(),
                "Serving Size": item["serving_size"],
                "Calories": item["calories"],
                "Fat (g)": item["fat_g"],
                "Protein (g)": item["protein_g"],
                "Carbs (g)": item["carbs_g"],
                "Fiber (g)": item["fiber_g"],
                "Total Sugar (g)": item["sugar_g"],
                "Rating": da.stars_display(stars),
            })
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)

        # Quick add
        selected_food = st.selectbox("Quick-add to today's log",
                                     ["— select —"] + [r["Food"] for r in rows])
        qty = st.number_input("Quantity (servings)", 0.5, 10.0, 1.0, 0.5)
        if selected_food != "— select —" and st.button("➕ Add to Log"):
            matching = next((i for i in results if i["name"].title() == selected_food), None)
            if matching:
                entry = {
                    "name": matching["name"].title(),
                    "quantity": f"{qty}×",
                    "serving_size": matching["serving_size"],
                    "calories": round(matching["calories"] * qty),
                    "fat_g": round(matching["fat_g"] * qty, 1),
                    "protein_g": round(matching["protein_g"] * qty, 1),
                    "carbs_g": round(matching["carbs_g"] * qty, 1),
                    "fiber_g": round(matching["fiber_g"] * qty, 1),
                    "sugar_g": round(matching["sugar_g"] * qty, 1),
                }
                add_entries([entry])
                st.success(f"Added {selected_food} to log!")
                st.rerun()


# ════════════════════════════════════════════════════════════════════════════
# TAB 4 — Daily Log
# ════════════════════════════════════════════════════════════════════════════
with tab_log:
    st.header("📋 Today's Food Log")

    log = get_today_log()
    goal_val = get_goal()
    total_today = sum(e.get("calories", 0) for e in log)
    pct_today = min(total_today / goal_val, 1.0)

    # Summary metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🔥 Total Calories", f"{total_today} kcal")
    c2.metric("🎯 Goal", f"{goal_val} kcal")
    remaining_today = goal_val - total_today
    c3.metric("📉 Remaining", f"{max(0, remaining_today)} kcal",
              delta=f"over by {abs(remaining_today)}" if remaining_today < 0 else None,
              delta_color="inverse")
    c4.metric("📝 Items Logged", str(len(log)))

    st.progress(pct_today, text=f"{pct_today*100:.1f}% of daily goal")

    if log:
        st.markdown("---")
        # Full nutrition table
        df_log = pd.DataFrame([{
            "Time": e.get("time", "—"),
            "Food": e.get("name", "—"),
            "Quantity": e.get("quantity", "—"),
            "Serving Size": e.get("serving_size", "—"),
            "Calories": e.get("calories", 0),
            "Fat (g)": e.get("fat_g", 0),
            "Protein (g)": e.get("protein_g", 0),
            "Carbs (g)": e.get("carbs_g", 0),
            "Fiber (g)": e.get("fiber_g", 0),
            "Total Sugar (g)": e.get("sugar_g", 0),
        } for e in log])

        st.dataframe(df_log, use_container_width=True, hide_index=True,
                     column_config={
                         "Calories": st.column_config.NumberColumn(format="%d kcal"),
                     })

        # Delete entries
        st.markdown("---")
        st.markdown("### Remove an entry")
        del_options = {f"🕐{e.get('time','')} — {e.get('name','')} ({e.get('calories',0)} kcal)": e["id"]
                       for e in log}
        del_sel = st.selectbox("Select entry to delete", ["— select —"] + list(del_options.keys()))
        if del_sel != "— select —" and st.button("🗑️ Delete Entry", type="primary"):
            delete_entry(del_options[del_sel])
            st.success("Entry deleted.")
            st.rerun()

        # ── Export to CSV ────────────────────────────────────────────────────
        st.markdown("---")
        csv_data = df_log.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Export to CSV",
            data=csv_data,
            file_name=f"nutriscan_{today_key()}.csv",
            mime="text/csv",
            type="primary",
        )
    else:
        st.info("🍽️ No food logged today. Use Scan Food or Chat to add items!")


# ════════════════════════════════════════════════════════════════════════════
# TAB 5 — Diet Specialist
# ════════════════════════════════════════════════════════════════════════════
with tab_specialist:
    st.header("👨‍⚕️ Diet Specialist Mode")
    st.markdown("Get professional nutrition advice for any food item.")

    all_foods = sorted(INDIAN_FOOD_DB.keys())
    chosen_name = st.selectbox("Choose a food to analyse",
                               ["— select —"] + [f.title() for f in all_foods])

    if chosen_name != "— select —":
        food_key = chosen_name.lower()
        food_data = {**INDIAN_FOOD_DB[food_key], "name": chosen_name}
        goal_sp = get_goal()

        analysis = da.full_diet_analysis(food_data, goal_sp)

        # ── Header card ──────────────────────────────────────────────────────
        stars_n = analysis["stars"]
        badge_class = "green-badge" if stars_n >= 4 else ("amber-badge" if stars_n == 3 else "red-badge")
        st.markdown(f"""
<div class="nutri-card" style="display:flex;align-items:center;gap:1.5rem">
  <div>
    <div style="font-size:1.4rem;font-weight:800">{chosen_name}</div>
    <div style="font-size:0.85rem;color:#8b949e">{food_data.get('serving_size','')}</div>
  </div>
  <div style="text-align:center">
    <div style="font-size:2rem">{analysis['stars_display']}</div>
    <span class="{badge_class}">{stars_n}/5 Stars</span>
  </div>
  <div style="font-size:0.85rem;color:#8b949e;flex:1">
    {analysis['rating_reason']}
  </div>
</div>
""", unsafe_allow_html=True)

        st.markdown("---")

        # ── Nutrition table ─────────────────────────────────────────────────
        st.markdown('<div class="section-header">📊 Nutritional Breakdown</div>', unsafe_allow_html=True)
        render_nutrition_table([food_data])

        # ── Health insights ─────────────────────────────────────────────────
        st.markdown('<div class="section-header">🏥 Health Insights</div>', unsafe_allow_html=True)
        insights = analysis["health_insights"]
        for label, text in [
            ("⚖️ Weight Loss", insights["weight_loss"]),
            ("🩸 Diabetes", insights["diabetes"]),
            ("❤️ Heart Health", insights["heart_health"]),
        ]:
            with st.expander(label, expanded=True):
                st.markdown(text)

        # ── Portion recommendation ──────────────────────────────────────────
        st.markdown('<div class="section-header">🍽️ Portion Recommendation</div>', unsafe_allow_html=True)
        st.markdown(f"""
<div class="nutri-card">
  {analysis['portion_recommendation']}
  <br><br>
  <span class="green-badge">
    {analysis['calories_pct_of_goal']}% of your {goal_sp} kcal daily goal
  </span>
</div>""", unsafe_allow_html=True)

        # ── Better alternatives ─────────────────────────────────────────────
        alts = analysis["alternatives"]
        if alts:
            st.markdown('<div class="section-header">✨ Healthier Alternatives</div>',
                        unsafe_allow_html=True)
            for alt in alts:
                st.markdown(f"• {alt}")
        else:
            st.markdown('<div class="section-header">✅ This is a healthy choice!</div>',
                        unsafe_allow_html=True)
            st.markdown("No swap needed — keep it up! 💪")

        # ── Daily context bar ───────────────────────────────────────────────
        st.markdown("---")
        st.markdown("### 📈 How this fits your day")
        today_total_sp = sum(e.get("calories", 0) for e in get_today_log())
        after = today_total_sp + food_data.get("calories", 0)
        after_pct = min(after / goal_sp, 1.0)
        st.markdown(f"After eating this: **{after} kcal** / {goal_sp} kcal")
        st.progress(after_pct)
        if after > goal_sp:
            st.warning(f"⚠️ Would push you {after - goal_sp} kcal over your daily goal.")
        else:
            st.success(f"✅ You'd still have {goal_sp - after} kcal remaining.")


# ════════════════════════════════════════════════════════════════════════════
# TAB 6 — Weekly Report
# ════════════════════════════════════════════════════════════════════════════
with tab_weekly:
    st.header("📊 Weekly Calorie Report")

    week = week_summary()
    goal_w = get_goal()

    if not any(d["calories"] > 0 for d in week):
        st.info("No data yet. Start logging food to see your weekly report!")
    else:
        # ── Plotly bar chart ─────────────────────────────────────────────────
        labels = [d["label"] for d in week]
        cals = [d["calories"] for d in week]
        goals = [goal_w] * 7

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=labels, y=cals,
            name="Calories",
            marker_color=[
                "#2ea043" if c <= goal_w else "#b91c1c"
                for c in cals
            ],
            text=[f"{c} kcal" if c > 0 else "No data" for c in cals],
            textposition="outside",
        ))
        fig.add_trace(go.Scatter(
            x=labels, y=goals,
            mode="lines",
            name=f"Goal ({goal_w} kcal)",
            line=dict(color="#f0883e", width=2, dash="dash"),
        ))
        fig.update_layout(
            title="7-Day Calorie Intake vs Goal",
            paper_bgcolor="#0d1117",
            plot_bgcolor="#161b22",
            font=dict(color="#e6edf3"),
            xaxis=dict(gridcolor="#21262d"),
            yaxis=dict(gridcolor="#21262d", title="Calories (kcal)"),
            legend=dict(bgcolor="#161b22", bordercolor="#21262d"),
            margin=dict(t=50, b=20),
        )
        st.plotly_chart(fig, use_container_width=True)

        # ── Summary table ─────────────────────────────────────────────────
        st.markdown("### Daily Breakdown")
        week_df = pd.DataFrame([{
            "Date": d["label"].replace("\n", " "),
            "Calories": d["calories"],
            "vs Goal": d["calories"] - goal_w if d["calories"] > 0 else None,
            "Items": d["entries"],
            "Status": (
                "✅ On track" if 0 < d["calories"] <= goal_w
                else ("⚠️ Over" if d["calories"] > goal_w
                      else "—")
            ),
        } for d in week])
        st.dataframe(week_df, use_container_width=True, hide_index=True,
                     column_config={
                         "Calories": st.column_config.NumberColumn(format="%d kcal"),
                         "vs Goal": st.column_config.NumberColumn(format="%+d kcal"),
                     })

        # ── Stats ─────────────────────────────────────────────────────────
        logged = [d for d in week if d["calories"] > 0]
        if logged:
            avg = sum(d["calories"] for d in logged) / len(logged)
            peak = max(logged, key=lambda d: d["calories"])
            best = min(logged, key=lambda d: abs(d["calories"] - goal_w))
            c1, c2, c3 = st.columns(3)
            c1.metric("📊 7-Day Average", f"{avg:.0f} kcal")
            c2.metric("📈 Highest Day", f"{peak['calories']} kcal",
                      peak["label"].replace("\n", " "))
            c3.metric("🎯 Closest to Goal", f"{best['calories']} kcal",
                      best["label"].replace("\n", " "))

        # ── Weekly CSV export ─────────────────────────────────────────────
        st.markdown("---")
        csv_w = week_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Export Weekly Report (CSV)",
            data=csv_w,
            file_name=f"nutriscan_weekly_{today_key()}.csv",
            mime="text/csv",
        )
