import streamlit as st
import pickle
import joblib
st.title("Movie recommendation system")

with open('movie_list.pkl', 'rb') as f:
    movies = pickle.load(f)


similarities=joblib.load('similarity.joblib')

def recommend(selected_movie_name, movies_df):
    movie_index=movies_df[movies_df['title']==selected_movie_name].index[0]
    distances=similarities[movie_index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]
    recommended_movies=[]
    for i in movies_list:
        recommended_movies.append(movies_df.iloc[i[0]].title)
    return recommended_movies

movies_df = movies
movies=movies['title'].values
selected_movie_name=st.selectbox(
    'Select a movie',
    movies
)
if st.button('Recommend'):
    st.write('You selected:', selected_movie_name)
    recommended_movies = recommend(selected_movie_name, movies_df)
    st.write('Recommended movies:')
    for movie in recommended_movies:
        st.write('-> ', movie)
