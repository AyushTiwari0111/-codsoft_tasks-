import streamlit as st


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="centered"
)


# ==========================================
# MOVIE DATA
# ==========================================

movies = {
    "The Dark Knight": {
        "genre": "Action",
        "description": "A superhero fights crime and protects Gotham City."
    },

    "Inception": {
        "genre": "Action",
        "description": "A thief enters people's dreams to steal information."
    },

    "The Matrix": {
        "genre": "Action",
        "description": "A hacker discovers that reality is not what it seems."
    },

    "Avengers: Endgame": {
        "genre": "Action",
        "description": "Superheroes unite to save the universe."
    },

    "Gladiator": {
        "genre": "Action",
        "description": "A Roman general seeks revenge after losing everything."
    },

    "Interstellar": {
        "genre": "Sci-Fi",
        "description": "Astronauts travel through space searching for a new home."
    },

    "The Martian": {
        "genre": "Sci-Fi",
        "description": "An astronaut struggles to survive alone on Mars."
    },

    "Titanic": {
        "genre": "Romance",
        "description": "Two people from different backgrounds fall in love."
    },

    "The Notebook": {
        "genre": "Romance",
        "description": "A romantic story about love and memories."
    },

    "Toy Story": {
        "genre": "Animation",
        "description": "Toys come to life when humans are not around."
    },

    "Finding Nemo": {
        "genre": "Animation",
        "description": "A father searches the ocean for his missing son."
    },

    "The Lion King": {
        "genre": "Animation",
        "description": "A young lion learns to become the king of his kingdom."
    }
}


# ==========================================
# RECOMMENDATION FUNCTION
# ==========================================

def recommend_movies(selected_movie):

    selected_genre = movies[selected_movie]["genre"]

    recommendations = []

    for movie, details in movies.items():

        # Don't recommend the movie
        # the user already selected
        if movie == selected_movie:
            continue

        # Compare genres
        if details["genre"] == selected_genre:
            recommendations.append(movie)

    return recommendations


# ==========================================
# USER INTERFACE
# ==========================================

st.title("🎬 Movie Recommendation System")

st.write(
    "Select a movie and the system will recommend "
    "other movies based on its genre."
)


# ==========================================
# MOVIE SELECTION
# ==========================================

selected_movie = st.selectbox(
    "🎥 Choose a movie:",
    list(movies.keys())
)


# ==========================================
# SHOW MOVIE INFORMATION
# ==========================================

st.subheader("Selected Movie")

st.write(
    f"**{selected_movie}**"
)

st.write(
    movies[selected_movie]["description"]
)

st.info(
    f"Genre: {movies[selected_movie]['genre']}"
)


# ==========================================
# RECOMMEND BUTTON
# ==========================================

if st.button("✨ Recommend Movies"):

    recommendations = recommend_movies(selected_movie)

    st.subheader("🎯 Recommended Movies")

    if recommendations:

        for i, movie in enumerate(recommendations, 1):

            st.write(
                f"**{i}. {movie}**"
            )

            st.caption(
                movies[movie]["description"]
            )

    else:

        st.warning(
            "No similar movies found."
        )


# ==========================================
# HOW IT WORKS
# ==========================================

st.divider()

st.subheader("🧠 How does it work?")

st.write("""
1. The user selects a movie.
2. The system finds the movie's genre.
3. The system compares that genre with other movies.
4. Movies with the same genre are selected.
5. The matching movies are displayed as recommendations.
""")


# ==========================================
# ABOUT
# ==========================================

st.divider()

st.subheader("About this project")

st.write("""
This is a content-based recommendation system.
It recommends movies based on the genre of the
movie selected by the user.
""")