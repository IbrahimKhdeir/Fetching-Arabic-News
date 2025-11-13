import streamlit as st
import requests
import json

# ===== إعدادات الصفحة =====
st.set_page_config(
    page_title="نظام التحرير الإعلامي",
    layout="wide",
    page_icon="📰",
    initial_sidebar_state="collapsed"
)

# ===== الـ Endpoints =====
EDIT_ENDPOINT = "http://localhost:5678/webhook-test/edit-text"
ENGLISH_NEWS_ENDPOINT = "http://localhost:5678/webhook-test/english-news"
ARABIC_NEWS_ENDPOINT = "http://localhost:5678/webhook-test/arabic-news"

# ===== CSS محسّن =====
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap');

* {
    font-family: 'Cairo', sans-serif !important;
}

.stApp {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
}

/* Header Style */
.main-header {
    background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
    padding: 2rem;
    border-radius: 20px;
    margin-bottom: 2rem;
    border: 2px solid #334155;
    box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    text-align: center;
}

.main-header h1 {
    color: #f1f5f9;
    font-size: 2.5rem;
    margin-bottom: 0.5rem;
    font-weight: 800;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.main-header p {
    color: #94a3b8;
    font-size: 1.1rem;
}

/* Card Styles */
.card {
    background: linear-gradient(135deg, #1e293b 0%, #334155 100%);
    padding: 1.8rem;
    border-radius: 20px;
    border: 2px solid #334155;
    box-shadow: 0 8px 30px rgba(0,0,0,0.4);
    margin-bottom: 1.5rem;
    transition: all 0.4s ease;
    position: relative;
    overflow: hidden;
}

.card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, #3b82f6, #8b5cf6, #ec4899, #3b82f6);
    background-size: 200% 100%;
    animation: gradientFlow 3s linear infinite;
}

@keyframes gradientFlow {
    0% { background-position: 0% 0%; }
    100% { background-position: 200% 0%; }
}

.card:hover {
    transform: translateY(-5px);
    box-shadow: 0 15px 50px rgba(59, 130, 246, 0.3);
    border-color: #3b82f6;
}

/* News Card */
.news-card {
    background: #1e293b;
    padding: 1.5rem;
    border-radius: 16px;
    border: 2px solid #334155;
    margin-bottom: 1rem;
    transition: all 0.3s ease;
    position: relative;
}

.news-card:hover {
    border-color: #3b82f6;
    box-shadow: 0 8px 25px rgba(59, 130, 246, 0.2);
    transform: translateX(-5px);
}

.news-card.selected {
    border-color: #10b981;
    background: linear-gradient(135deg, #1e293b 0%, #064e3b 100%);
    box-shadow: 0 8px 25px rgba(16, 185, 129, 0.3);
}

.news-title {
    font-size: 1.3rem;
    font-weight: 700;
    color: #f1f5f9;
    margin-bottom: 0.8rem;
    line-height: 1.6;
}

.news-desc {
    color: #cbd5e1;
    line-height: 1.8;
    margin-bottom: 1rem;
    font-size: 1rem;
}

.news-meta {
    font-size: 0.85rem;
    color: #64748b;
    padding-top: 0.8rem;
    border-top: 1px solid #334155;
    display: flex;
    gap: 1rem;
    align-items: center;
}

/* Badge */
.badge {
    display: inline-block;
    padding: 6px 16px;
    background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
    border-radius: 20px;
    color: white;
    font-size: 0.85rem;
    font-weight: 600;
    margin-bottom: 0.5rem;
    box-shadow: 0 2px 8px rgba(59, 130, 246, 0.3);
}

.badge.selected {
    background: linear-gradient(135deg, #10b981 0%, #059669 100%);
    box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)
# ===== Session State =====
if "edited_text" not in st.session_state:
    st.session_state.edited_text = None
if "english_news_list" not in st.session_state:
    st.session_state.english_news_list = []
if "arabic_news_list" not in st.session_state:
    st.session_state.arabic_news_list = []
if "selected_english_news" not in st.session_state:
    st.session_state.selected_english_news = None
if "selected_arabic_news" not in st.session_state:
    st.session_state.selected_arabic_news = None
if "edited_english_news" not in st.session_state:
    st.session_state.edited_english_news = None
if "arabic_result" not in st.session_state:
    st.session_state.arabic_result = None
if "filter_keyword" not in st.session_state:
    st.session_state.filter_keyword = ""

# ===== Helper Functions =====
def post_edit_text(policy, text):
    """إرسال النص للتحرير"""
    try:
        resp = requests.post(
            EDIT_ENDPOINT,
            json={"policy": policy, "text": text},
            timeout=60
        )
        resp.raise_for_status()

        data = resp.json()
        if isinstance(data, list):
            return data[0].get("text") or data[0].get("output")
        elif isinstance(data, dict):
            return data.get("text") or data.get("output")
        return resp.text
    except Exception as e:
        return f"❌ خطأ: {str(e)}"


def fetch_english_news():
    """جلب الأخبار الإنجليزية المترجمة"""
    try:
        resp = requests.post(ENGLISH_NEWS_ENDPOINT, timeout=60)
        resp.raise_for_status()

        raw = resp.json()
        news = []

        for item in raw:
            block = item.get("output", item)
            news.append({
                "title_ar": block.get("title_ar", ""),
                "description_ar": block.get("description_ar", ""),
                "source_link": block.get("source_link", ""),
                "date": block.get("date", "")
            })

        return news, None
    except Exception as e:
        return [], str(e)


def fetch_arabic_news():
    """جلب الأخبار العربية من المصادر المحلية"""
    try:
        resp = requests.post(ARABIC_NEWS_ENDPOINT, json={}, timeout=90)
        resp.raise_for_status()

        raw = resp.json()
        items = raw if isinstance(raw, list) else raw.get('data', [raw])

        news = []
        for item in items:
            if isinstance(item, dict):
                news.append({
                    "title": item.get("title", "بدون عنوان"),
                    "description": item.get("description", "لا يوجد وصف"),
                    "link": item.get("link", "#"),
                    "pubDate": item.get("pubDate", "غير محدد")
                })

        return news, None
    except Exception as e:
        return [], str(e)


def format_english_news(news):
    """تنسيق الخبر الإنجليزي للتحرير"""
    return f"""العنوان: {news['title_ar']}

الوصف: {news['description_ar']}

التاريخ: {news['date']}

المصدر: {news['source_link']}
"""


def format_arabic_news(news):
    """تنسيق الخبر العربي للتحرير"""
    return f"""العنوان: {news['title']}

الوصف: {news['description']}

التاريخ: {news['pubDate']}

الرابط: {news['link']}
"""


# ===== Header =====
st.markdown("""
<div class='main-header'>
    <h1>✨ نظام التحرير الإعلامي المتطور</h1>
    <p>منصة متكاملة لتحرير ونشر الأخبار بسياسات تحريرية متعددة</p>
</div>
""", unsafe_allow_html=True)

# ===== Tabs =====
tab1, tab2, tab3 = st.tabs(["✍️ محرّر النصوص", "🌍 الأخبار الإنجليزية المترجمة", "📰 الأخبار العربية"])


# ===== Tab 1: Text Editor =====
with tab1:
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown("### 📝 أدخل النص المراد تحريره")
    user_text = st.text_area(
        "النص الأصلي",
        height=250,
        key="manual_text",
        label_visibility="collapsed",
        placeholder="اكتب أو الصق النص هنا..."
    )

    st.markdown("</div>", unsafe_allow_html=True)

    if user_text.strip():
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🎯 اختر السياسة التحريرية")

        col1, col2, col3 = st.columns(3)

        with col1:
            if st.button("📚 مركز النجاح الإعلامي", use_container_width=True, key="manual_najah"):
                with st.spinner("⏳ جاري التحرير..."):
                    st.session_state.edited_text = post_edit_text("Najah Media", user_text)

        with col2:
            if st.button("📺 إذاعة وتلفزيون غزة", use_container_width=True, key="manual_gaza"):
                with st.spinner("⏳ جاري التحرير..."):
                    st.session_state.edited_text = post_edit_text("Gaza TV", user_text)

        with col3:
            if st.button("📰 موقع النجاح الإخباري", use_container_width=True, key="manual_news"):
                with st.spinner("⏳ جاري التحرير..."):
                    st.session_state.edited_text = post_edit_text("Najah News", user_text)

        st.markdown("</div>", unsafe_allow_html=True)

    if st.session_state.edited_text:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### ✅ النتيجة النهائية")
        st.markdown(
            f"<div class='edited-output'>{st.session_state.edited_text}</div>",
            unsafe_allow_html=True
        )
        st.markdown("</div>", unsafe_allow_html=True)



# ===== Tab 2: English News =====
with tab2:
    st.markdown("### 🌍 جلب الأخبار الإنجليزية المترجمة")

    if st.button("🌐 جلب الأخبار الإنجليزية", use_container_width=False):
        with st.spinner("⏳ جاري جلب الأخبار..."):
            news, error = fetch_english_news()
            if error:
                st.markdown(f"<div class='error-box'>❌ {error}</div>", unsafe_allow_html=True)
            else:
                st.session_state.english_news_list = news
                st.session_state.selected_english_news = None
                st.session_state.edited_english_news = None
                st.markdown(
                    f"<div class='success-box'>✅ تم جلب {len(news)} خبراً بنجاح!</div>",
                    unsafe_allow_html=True
                )
    if st.session_state.english_news_list:
        st.markdown("### 🗞️ جميع الأخبار المترجمة:")

        for i, news in enumerate(st.session_state.english_news_list):
            is_selected = st.session_state.selected_english_news == i
            card_class = "news-card selected" if is_selected else "news-card"
            badge_class = "badge selected" if is_selected else "badge"

            st.markdown(f"""
            <div class='{card_class}'>
                <span class='{badge_class}'>خبر #{i + 1}</span>
                <div class='news-title'>{news['title_ar']}</div>
                <div class='news-desc'>{news['description_ar']}</div>
                <div class='news-meta'>
                    <span>📅 {news['date']}</span>
                    <a href="{news['source_link']}" target="_blank" style="color: #3b82f6;">🔗 المصدر</a>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"✅ اختيار هذا الخبر", key=f"select_eng_{i}"):
                st.session_state.selected_english_news = i
                st.session_state.edited_english_news = None
                st.rerun()

        # في حال اختيار خبر إنجليزي
        if st.session_state.selected_english_news is not None:
            idx = st.session_state.selected_english_news
            selected = st.session_state.english_news_list[idx]

            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("### ✅ الخبر المختار:")
            st.markdown(f"""
            <div style='background:#0f172a;padding:1rem;border-radius:12px;color:#cbd5e1;'>
                {format_english_news(selected)}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("### 🎯 اختر سياسة لتحرير الخبر:")

            col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
            base_text = format_english_news(selected)

            with col1:
                if st.button("📚 Najah Media", key="eng_najah"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.edited_english_news = post_edit_text("Najah Media", base_text)
                        st.rerun()

            with col2:
                if st.button("📺 Gaza TV", key="eng_gaza"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.edited_english_news = post_edit_text("Gaza TV", base_text)
                        st.rerun()

            with col3:
                if st.button("📰 Najah News", key="eng_news"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.edited_english_news = post_edit_text("Najah News", base_text)
                        st.rerun()

            with col4:
                if st.button("🔄 إلغاء", key="eng_cancel"):
                    st.session_state.selected_english_news = None
                    st.session_state.edited_english_news = None
                    st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

            if st.session_state.edited_english_news:
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.markdown("### ✅ النص بعد تطبيق السياسة التحريرية")
                st.markdown(
                    f"<div class='edited-output'>{st.session_state.edited_english_news}</div>",
                    unsafe_allow_html=True
                )
                st.markdown("</div>", unsafe_allow_html=True)



# ============================
# ===== Tab 3: Arabic News ===
# ============================

with tab3:
    st.markdown("### 📰 الأخبار العربية من المصادر الفلسطينية")
    st.markdown("<p style='color:#94a3b8;'>معاً - شهاب - القدس</p>", unsafe_allow_html=True)

    if st.button("🌐 جلب الأخبار العربية", use_container_width=True):
        with st.spinner("⏳ جاري جلب الأخبار..."):
            news, error = fetch_arabic_news()
            if error:
                st.markdown(f"<div class='error-box'>❌ {error}</div>", unsafe_allow_html=True)
            else:
                st.session_state.arabic_news_list = news
                st.session_state.selected_arabic_news = None
                st.session_state.arabic_result = None
                st.markdown(
                    f"<div class='success-box'>✅ تم جلب {len(news)} خبراً بنجاح!</div>",
                    unsafe_allow_html=True
                )

    # عرض الأخبار
    if st.session_state.arabic_news_list:
        st.markdown("### 🗞️ جميع الأخبار:")

        for idx, news in enumerate(st.session_state.arabic_news_list):

            is_selected = (st.session_state.selected_arabic_news == idx)
            card_class = "news-card selected" if is_selected else "news-card"
            badge_class = "badge selected" if is_selected else "badge"

            st.markdown(f"""
            <div class='{card_class}'>
                <span class='{badge_class}'>خبر #{idx + 1}</span>
                <div class='news-title'>{news['title']}</div>
                <div class='news-desc'>{news['description'][:250]}...</div>
                <div class='news-meta'>
                    <span>📅 {news['pubDate']}</span>
                    <a href="{news['link']}" target="_blank" style="color:#3b82f6;">🔗 المصدر</a>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"✅ اختيار هذا الخبر", key=f"select_ar_{idx}"):
                st.session_state.selected_arabic_news = idx
                st.session_state.arabic_result = None
                st.rerun()

        # ===== إذا تم اختيار خبر =====
        if st.session_state.selected_arabic_news is not None:

            idx = st.session_state.selected_arabic_news
            news = st.session_state.arabic_news_list[idx]

            st.markdown("<div class='card'>", unsafe_allow_html=True)
            st.markdown("### ✅ الخبر المختار:")
            st.markdown(f"""
            <div style='background:#0f172a;padding:1rem;border-radius:12px;color:#cbd5e1;line-height:1.8'>
                {format_arabic_news(news)}
            </div>
            """, unsafe_allow_html=True)

            st.markdown("### 🎯 اختر السياسة التحريرية:")

            col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
            base_text = format_arabic_news(news)

            with col1:
                if st.button("📚 Najah Media", key="ar_najah"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.arabic_result = post_edit_text("Najah Media", base_text)
                        st.rerun()

            with col2:
                if st.button("📺 Gaza TV", key="ar_gaza"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.arabic_result = post_edit_text("Gaza TV", base_text)
                        st.rerun()

            with col3:
                if st.button("📰 Najah News", key="ar_news"):
                    with st.spinner("⏳ جاري التحرير..."):
                        st.session_state.arabic_result = post_edit_text("Najah News", base_text)
                        st.rerun()

            with col4:
                if st.button("🔄 إلغاء", key="ar_cancel"):
                    st.session_state.selected_arabic_news = None
                    st.session_state.arabic_result = None
                    st.rerun()

            st.markdown("</div>", unsafe_allow_html=True)

            # ===== عرض النص الناتج بعد تطبيق السياسة =====
            if st.session_state.arabic_result:
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.markdown("### ✅ النص بعد تطبيق السياسة التحريرية")

                st.markdown(
                    f"<div class='edited-output'>{st.session_state.arabic_result}</div>",
                    unsafe_allow_html=True
                )

                with st.expander("📋 نسخ النص المحرر"):
                    st.code(st.session_state.arabic_result, language=None)

                st.markdown("</div>", unsafe_allow_html=True)
