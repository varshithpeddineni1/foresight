import streamlit as st
import plotly.graph_objects as go
from search_engine import (
    get_google_trends,
    get_international_news,
    get_trending_now,
    calculate_us_gap
)
from ai_brain import analyze_trend

# ── PAGE CONFIG ────────────────────────
st.set_page_config(
    page_title="Foresight",
    page_icon="🔍",
    layout="wide"
)

# ── CUSTOM STYLING ─────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 48px;
        font-weight: 800;
        color: #1a1a2e;
        text-align: center;
    }
    .subtitle {
        font-size: 18px;
        color: #666;
        text-align: center;
        margin-bottom: 30px;
    }
    .opportunity-card {
        background: #f8f9fa;
        border-radius: 10px;
        padding: 20px;
        border-left: 4px solid #4CAF50;
    }
</style>
""", unsafe_allow_html=True)

# ── HEADER ─────────────────────────────
st.markdown(
    '<div class="main-title">🔍 Foresight</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="subtitle">See What\'s Coming — '
    'Find Tomorrow\'s Market Today</div>',
    unsafe_allow_html=True
)

st.divider()

# ── SEARCH BAR ─────────────────────────
col1, col2 = st.columns([3, 1])

with col1:
    keyword = st.text_input(
        "",
        placeholder="🔍 Search any trend, product, or market...",
        label_visibility="collapsed"
    )

with col2:
    search_clicked = st.button(
        "Find Opportunities 🚀",
        use_container_width=True
    )

# ── COUNTRIES TO SEARCH ────────────────
with st.expander("🌍 Select Countries to Search"):
    country_options = {
        'GB': '🇬🇧 United Kingdom',
        'AU': '🇦🇺 Australia',
        'IN': '🇮🇳 India',
        'DE': '🇩🇪 Germany',
        'CA': '🇨🇦 Canada',
        'JP': '🇯🇵 Japan',
        'BR': '🇧🇷 Brazil',
        'US': '🇺🇸 United States'
    }
    
    selected = st.multiselect(
        "Compare trends across:",
        options=list(country_options.keys()),
        format_func=lambda x: country_options[x],
        default=['GB', 'AU', 'IN', 'DE', 'US']
    )

# ── TRENDING NOW SIDEBAR ───────────────
with st.sidebar:
    st.markdown("### 🔥 Trending Now")
    st.markdown("*What UK is searching today:*")
    trending_uk = get_trending_now('united_kingdom')
    for i, trend in enumerate(trending_uk[:8], 1):
        st.markdown(f"{i}. {trend}")
    
    st.divider()
    
    st.markdown("*What Australia is searching:*")
    trending_au = get_trending_now('australia')
    for i, trend in enumerate(trending_au[:8], 1):
        st.markdown(f"{i}. {trend}")

# ── MAIN SEARCH RESULTS ────────────────
if search_clicked and keyword:
    
    with st.spinner(
        f'🌍 Searching {len(selected)} countries for "{keyword}"...'
    ):
        trend_data = get_google_trends(keyword, selected)
        news_data = get_international_news(keyword)
        gap_score = calculate_us_gap(trend_data)
    
    # ── RESULTS HEADER ─────────────────
    st.markdown(f"## 📊 Foresight Report: *{keyword}*")
    
    # ── KEY METRICS ────────────────────
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            "🎯 US Gap Score",
            f"{gap_score}/100"
        )
    
    with col2:
        if trend_data:
            max_country = max(
                trend_data,
                key=trend_data.get
            )
            st.metric(
                "🔥 Hottest Market",
                max_country,
                f"{trend_data[max_country]}/100"
            )
    
    with col3:
        us_interest = trend_data.get('US', 0)
        st.metric(
            "🇺🇸 US Interest",
            f"{us_interest}/100"
        )
    
    with col4:
        st.metric(
            "📰 News Articles",
            len(news_data)
        )
    
    # ── OPPORTUNITY SIGNAL ─────────────
    if gap_score >= 70:
        st.success(
            f"🚨 HIGH OPPORTUNITY DETECTED! "
            f"Gap Score: {gap_score}/100 — "
            f"Act before US market catches up!"
        )
    elif gap_score >= 40:
        st.warning(
            f"⚠️ MODERATE OPPORTUNITY — "
            f"Gap Score: {gap_score}/100"
        )
    else:
        st.info(
            f"📊 LOW GAP — Score: {gap_score}/100 — "
            f"US market already aware of this trend"
        )
    
    # ── TREND CHART ────────────────────
    st.markdown("### 🌍 Global Interest Comparison")
    
    if trend_data:
        fig = go.Figure(data=[
            go.Bar(
                x=list(trend_data.keys()),
                y=list(trend_data.values()),
                marker_color=[
                    '#4CAF50' if k != 'US'
                    else '#FF5722'
                    for k in trend_data.keys()
                ],
                text=list(trend_data.values()),
                textposition='auto'
            )
        ])
        
        fig.update_layout(
            title=f'Interest in "{keyword}" by Country (0-100)',
            xaxis_title="Country",
            yaxis_title="Interest Score",
            plot_bgcolor='white',
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    # ── AI ANALYSIS ────────────────────
    st.markdown("### 🧠 Foresight Intelligence Report")
    
    with st.spinner("🤖 Analyzing opportunity..."):
        ai_report = analyze_trend(
            keyword,
            trend_data,
            news_data,
            gap_score
        )
    
    st.markdown(
        f'<div class="opportunity-card">{ai_report}</div>',
        unsafe_allow_html=True
    )
    
    # ── LATEST NEWS ────────────────────
    if news_data:
        st.markdown("### 📰 Latest International News")
        
        for article in news_data[:6]:
            with st.expander(
                f"📄 {article['title'][:80]}..."
                if article['title'] else "📄 Article"
            ):
                st.write(
                    f"**Source:** {article['source']}"
                )
                st.write(
                    f"**Published:** "
                    f"{article['published'][:10]}"
                )
                if article['description']:
                    st.write(article['description'])
                st.markdown(
                    f"[Read Full Article]({article['url']})"
                )

elif search_clicked and not keyword:
    st.error("Please enter a trend to search!")

# ── FOOTER ─────────────────────────────
st.divider()
st.markdown(
    "*Built by Varshith Peddineni — "
    "MS in Artificial Intelligence, UNT*"
)