
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

try:
    from openai import OpenAI
    OPENAI_OK = True
except Exception:
    OPENAI_OK = False

st.set_page_config(page_title="AI Water Graph Pro v3", page_icon="💧")
st.title("💧 AI Water Graph Pro v3")
st.markdown("Суды тұтыну мен үнемдеуді есептейтін, график сызатын және ЖИ кеңес беретін қосымша.")
st.caption("Автор: Алдаберген Алпамыс")

st.sidebar.header("Параметрлер")
days = st.sidebar.number_input("Күн саны", min_value=1, value=7, step=1)

st.header("1) Деректер енгізу")
st.write("Күн сайынғы тұтынған және үнемделген суды литрмен енгізіңіз.")
consumed, saved = [], []
c1, c2 = st.columns(2)
for i in range(days):
    c = c1.number_input(f"{i+1}-күн • Тұтынған су (л)", min_value=0.0, key=f"c_{i}")
    s = c2.number_input(f"{i+1}-күн • Үнемделген су (л)", min_value=0.0, key=f"s_{i}")
    consumed.append(c); saved.append(s)

df = pd.DataFrame({
    "Күн": [f"{i+1}-күн" for i in range(days)],
    "Тұтынған су (л)": consumed,
    "Үнемделген су (л)": saved
})

st.subheader("Кесте")
st.dataframe(df, use_container_width=True)

st.header("2) График")
fig, ax = plt.subplots()
ax.plot(df["Күн"], df["Тұтынған су (л)"], marker="o", label="Тұтынған су (л)")
ax.plot(df["Күн"], df["Үнемделген су (л)"], marker="s", label="Үнемделген су (л)")
ax.set_xlabel("Күндер")
ax.set_ylabel("Су көлемі (л)")
ax.set_title("Суды тұтыну және үнемдеу динамикасы")
ax.legend()
st.pyplot(fig)

st.header("3) Жалпы есеп")
total_c = float(sum(consumed))
total_s = float(sum(saved))
st.write(f"**Барлық тұтынған су:** {total_c:.2f} л")
st.write(f"**Барлық үнемделген су:** {total_s:.2f} л")
if total_c > 0:
    percent = total_s / total_c * 100
    st.write(f"**Үнемдеу пайызы:** {percent:.1f}%")
else:
    st.write("**Үнемдеу пайызы:** 0%")

st.header("4) Жасанды интеллект кеңесі")
st.caption("OpenAI API кілтін Secrets арқылы енгізсеңіз, ЖИ талдау жасайды.")
if st.button("💬 AI талдау жасау"):
    if not OPENAI_OK:
        st.warning("openai кітапханасы орнатылмаған.")
    else:
        api_key = st.secrets.get("OPENAI_API_KEY") if "OPENAI_API_KEY" in st.secrets else os.getenv("OPENAI_API_KEY")
        if not api_key:
            st.error("API кілті табылмады. OPENAI_API_KEY орнатыңыз.")
        else:
            try:
                client = OpenAI(api_key=api_key)
                prompt = f"Су тұтыну деректері: {consumed}. Үнемдеу: {saved}. Талдау мен 3 кеңес жаз."
                resp = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}]
                )
                st.success("AI кеңесі:")
                st.write(resp.choices[0].message.content)
            except Exception as e:
                st.error(f"AI шақыру қатесі: {e}")

st.markdown("---")
st.caption("© 2025 AI Water Graph Pro v3 • Автор: Алдаберген Алпамыс")
