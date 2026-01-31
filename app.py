import pickle
import streamlit as st
import pandas as pd
import requests
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv('API_KEY')


def fetch_poster(movie_id):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    data = requests.get(url).json()
    return "https://image.tmdb.org/t/p/w500" + data['poster_path']


movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity_matrix.pkl', 'rb'))


def recommend(movie):
    movie_index = movies[movies['title'] == movie].index
    if len(movie_index) == 0:
        return [], []
    movie_index = movie_index[0]


    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x:x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        movie_id = movies.iloc[i[0]].movie_id
        # fetch poster from api 
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies, recommended_movies_posters



st.title("Movies Recommender System")

selected_movie_name = st.selectbox(
    "Select the movie from below",
    movies['title'].values
)
st.write("You selected:", selected_movie_name)

if st.button("Recommend", type="primary"):
    st.write("Your recommendations based on selected movies..")
    names, posters = recommend(selected_movie_name)

    col1, col2, col3, col4, col5 = st.columns(5)

    cols = [col1, col2, col3, col4, col5]

    for idx, col in enumerate(cols):
        with col:
            st.image(posters[idx])
            st.markdown(
                f"<p style='text-align:center; font-size:15px; font-weight:600'>{names[idx]}</p>",
                unsafe_allow_html=True
            )

