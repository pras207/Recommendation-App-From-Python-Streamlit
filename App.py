import streamlit as st

st.title("🎬 Movie Recommendation App")

selected_movie = st.selectbox("Pilih film favorit:", movies["title"].values)

if st.button("Cari Rekomendasi"):
    recs = recommend(selected_movie)
    st.write("Film mirip dengan:", selected_movie)
    for r in recs:
        st.write("- ", r)