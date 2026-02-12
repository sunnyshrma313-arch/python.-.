import streamlit as st

# Page setup
st.set_page_config(page_title="Happy Birthday Teacher!", page_icon="🙏")

# --- MUSIC SECTION (YouTube Fix) ---
st.write("🎵 **Play Birthday Background Music:**")
# YouTube link with start time (56:00 = 3360 seconds)
youtube_url = "https://www.youtube.com/watch?v=QC_x6aWwSNQ&t=3360s"
st.video(youtube_url) 

# --- HEADER (No numbers, No errors!) ---
st.balloons() 
st.title("🎂 जन्मदिनस्य शुभाशयाः")
st.header("To Our Respected Sanskrit Teacher 🙏")

# --- SANSKRIT SHLOKA SECTION ---
st.divider()
st.subheader("A Special Shloka for You:")
st.info("""
**गुरुर्ब्रह्मा गुरुर्विष्णुः गुरुर्देवो महेश्वरः ।** **गुरुः साक्षात् परब्रह्म तस्मै श्रीगुरवे नमः ॥**
""")

# --- YOUR MESSAGE ---
st.write("""
**Respected Teacher,** You don't just teach us Sanskrit; you teach us life values. 
On your birthday, we wish you immense health and happiness! 
Thank you for being such an inspiration to all of us.
""")

# --- SURPRISE BUTTON ---
if st.button('Click for Guru-Vandana'):
    st.snow() 
    st.success("May your wisdom continue to guide us! ✨")

# --- REASONS SECTION ---
with st.expander("Why you are the best teacher AND MY 2ND FAVORITE TEACHER💎:"):
    st.write("1. You make Sanskrit so easy to understand🎀.")
    st.write("2. Your patience is like a saint's😇.")
    st.write("3. You always have the best stories😁.")

st.markdown("---")
st.caption("Developed with ❤️ and respect by your student MANJOT 😇.")
