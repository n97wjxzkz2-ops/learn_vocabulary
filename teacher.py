import streamlit as st
import json
import os
from datetime import datetime

# Настройки страницы (как у профи)
st.set_page_config(page_title="LingoVibe | Smart Vocab", page_icon="💎", layout="wide")

# Профессиональный CSS дизайн
st.markdown("""
    <style>
    /* Главный шрифт и фон */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    .stApp {
        background-color: #F8FAFC;
    }

    /* Стилизация карточек слов */
    .word-card {
        background: white;
        border: 1px solid #E2E8F0;
        padding: 24px;
        border-radius: 16px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        margin-bottom: 20px;
        transition: all 0.3s ease;
    }
    
    .word-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        border-color: #6366F1;
    }

    .word-title {
        color: #1E293B;
        font-size: 22px;
        font-weight: 800;
        margin-bottom: 4px;
    }

    .word-trans {
        color: #6366F1;
        font-size: 18px;
        font-weight: 600;
    }

    /* Кастомная кнопка */
    .stButton>button {
        background: linear-gradient(90deg, #6366F1 0%, #4F46E5 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 12px;
        font-weight: 600;
        width: 100%;
        transition: opacity 0.2s;
    }
    
    .stButton>button:hover {
        opacity: 0.9;
        color: white;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Логика базы данных ---
DB_FILE = "words_db.json"
def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

if 'words' not in st.session_state:
    st.session_state.words = load_data()

# --- ВЕРХНЯЯ ПАНЕЛЬ ---
st.markdown("<h1 style='text-align: center; color: #1E293B;'>💎 LingoVibe</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748B;'>Интеллектуальная система управления твоим словарем</p>", unsafe_allow_html=True)

# --- ОСНОВНОЙ КОНТЕНТ ---
col1, col2 = st.columns([1, 2], gap="large")

with col1:
    st.markdown("### ➕ Добавить")
    with st.container():
        new_word = st.text_input("Слово", placeholder="Напр: Serendipity")
        new_trans = st.text_input("Перевод", placeholder="Напр: Интуиция")
        
        if st.button("Сохранить в базу"):
            if new_word and new_trans:
                st.session_state.words[new_word] = {
                    "trans": new_trans,
                    "date": datetime.now().strftime("%d.%m.%Y")
                }
                save_data(st.session_state.words)
                st.toast("Слово сохранено!", icon="✅")
            else:
                st.error("Заполни поля")

with col2:
    st.markdown("### 📚 Твой словарь")
    if not st.session_state.words:
        st.info("Тут будут твои слова. Добавь что-нибудь!")
    else:
        # Поиск
        search = st.text_input("🔍 Поиск по словарю...")
        
        for w, info in reversed(list(st.session_state.words.items())):
            if search.lower() in w.lower() or search.lower() in info['trans'].lower():
                st.markdown(f"""
                    <div class="word-card">
                        <div class="word-title">{w}</div>
                        <div class="word-trans">{info['trans']}</div>
                        <div style='color: #94A3B8; font-size: 12px; margin-top: 10px;'>Добавлено: {info['date']}</div>
                    </div>
                """, unsafe_allow_html=True)