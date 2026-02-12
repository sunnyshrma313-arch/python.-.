import streamlit as st

# Page setup
st.set_page_config(page_title="Happy Birthday Teacher!", page_icon="🙏")

# --- MUSIC SECTION ---
st.write("🎵 **Press Play for Birthday Vibes:**")
st.audio("https://youtu.be/QC_x6aWwSNQ?si=dSEUOE4FfaG5tXVC") 

# --- HEADER (Balloons fixed) ---
st.balloons() 
st.title("🎂 जन्मदिनस्य शुभाशयाः")
st.header("To Our Respected Sanskrit Teacher 🙏")

# --- TEACHER IMAGE ---
st.image("https://via.placeholder.com/700x400", caption="विद्या ददाति विनयं (Knowledge gives humility)")

# --- SANSKRIT SHLOKA ---
st.divider()
st.subheader("A Special Shloka for You:")
st.info("""
**गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः ।** **गुरुः साक्षात् परब्रह्म तस्मै श्रीगुरवे नमः ॥**
""")

# --- YOUR MESSAGE ---
st.write("""
**Respected Teacher,** You don't just teach us Sanskrit; you teach us life values. 
On your birthday, we wish you immense health and happiness!
""")

# --- SURPRISE BUTTON ---
if st.button('Click for Guru-Vandana'):
    st.snow(30)
    st.success("May your wisdom continue to guide us! ✨")

# --- REASONS SECTION (Ab added hai!) ---
with st.expander("Why you are the best teacher and my 2nd favorite teacher💎:"):
    st.write("1. You make Sanskrit so easy to understand🎀.")
    st.write("2. Your patience is like a saint's😇.")
    st.write("3. You always have the best stories😁.")

st.markdown("---")
st.caption("Developed with ❤️ and respect by your student manjot😊.")
