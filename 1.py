# Import required libraries
import streamlit as st
import pandas as pd
import google.generativeai as genai
import os
from dotenv import load_dotenv

# ============================================
# STEP 1: Setup Gemini AI
# ============================================
load_dotenv()  # Load API key from .env file
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-3.1-flash-lite")

# ============================================
# STEP 2: Load and Clean Movie Data
# ============================================
# Load the IMDb dataset
movies = pd.read_csv("IMDb-movies.csv", low_memory=False)

# Select only the columns we need
movies = movies[['title', 'genre', 'description', 'avg_vote', 'votes', 'year', 'director', 'actors']]

# Remove movies without title or description
movies.dropna(subset=['title', 'description'], inplace=True)

# Convert year to numbers
movies['year'] = pd.to_numeric(movies['year'], errors='coerce')

# Filter out fake movies (require at least 10,000 votes)
movies = movies[movies['votes'] >= 10000]

# Create a combined search text from title, genre, and description
movies['search_text'] = (
    movies['title'].fillna('') + ' ' +
    movies['genre'].fillna('') + ' ' +
    movies['description'].fillna('')
).str.lower()

# ============================================
# STEP 3: Streamlit UI Setup
# ============================================
st.set_page_config(
    page_title="Joya Biswas's AI Movie Agent",
    page_icon="🎬",
    layout="centered"
)

# Custom CSS for styling
st.markdown("""
    <style>
    .main-title {
        text-align: center;
        color: #667eea;
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    .subtitle {
        text-align: center;
        color: #888;
        font-size: 1.2rem;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Display title
st.markdown('<h1 class="main-title">🎬 JOYA BISWAS\'S</h1>', unsafe_allow_html=True)
st.markdown('<h2 class="main-title">Conversational AI Movie Agent</h2>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Powered by Gemini AI & IMDb Dataset (85,000+ Movies)</p>', unsafe_allow_html=True)

st.write("### 💬 Ask Joya's AI Agent")
st.write("Tell me what kind of movie you're looking for in natural language!")

# ============================================
# STEP 4: Get User Input
# ============================================
user_input = st.text_input(
    "🎯 What kind of movie do you want?",
    placeholder="Example: I want a mind-bending psychological thriller",
    help="Type naturally - the AI will understand!"
)

# ============================================
# STEP 5: Search and Display Results
# ============================================
if st.button("🤖 Ask Joya's AI Agent", type="primary"):

    # Search for movies matching user input
    matching_movies = movies[
        movies['search_text'].str.contains(user_input.lower(), case=False, na=False)
    ].sort_values('avg_vote', ascending=False).head(5)

    # If no matches, show popular movies instead
    if matching_movies.empty:
        matching_movies = movies.sort_values(['votes', 'avg_vote'], ascending=False).head(5)
        st.warning("No matches found. Here are some popular movies instead:")
    else:
        st.success(f"✨ Found {len(matching_movies)} movies matching '{user_input}'!")

    st.markdown("### 🎬 Recommended Movies")

    # Display each movie in an expandable card
    for idx, (_, movie) in enumerate(matching_movies.iterrows(), 1):
        # Format movie details
        year_str = f"{int(movie['year'])}" if pd.notna(movie['year']) else 'N/A'
        rating_str = f"⭐ {movie['avg_vote']}/10" if pd.notna(movie['avg_vote']) else ''
        votes_str = f"({int(movie['votes']):,} votes)" if pd.notna(movie['votes']) else ''

        # Show movie in expandable section
        with st.expander(f"**{idx}. 🎥 {movie['title']}** ({year_str}) {rating_str} {votes_str}"):
            st.write(f"**Genre:** {movie['genre']}")
            st.write(f"**Description:** {movie['description']}")
            if pd.notna(movie['director']):
                st.write(f"**Director:** {movie['director']}")
            if pd.notna(movie['actors']):
                actors_short = movie['actors'][:100] + "..." if len(str(movie['actors'])) > 100 else movie['actors']
                st.write(f"**Cast:** {actors_short}")

    # ============================================
    # STEP 6: Get AI Explanation from Gemini
    # ============================================
    movie_list = matching_movies['title'].tolist()

    # Create prompt for Gemini AI
    prompt = f"""
    You are Joya Biswas's AI Movie Agent - a friendly, enthusiastic movie expert.

    The user said: "{user_input}"

    Recommended movies:
    {movie_list}

    Respond in a warm, conversational tone as if you're Joya's personal AI assistant.

    Explain briefly (2-3 sentences) why these movies are perfect for what they're looking for.
    Be enthusiastic and specific about what makes each recommendation special.
    """

    # Call Gemini API
    with st.spinner("🤖 Joya's AI Agent is thinking..."):
        response = model.generate_content(prompt)

    # Display AI response
    st.markdown("---")
    st.markdown("### 🤖 Joya's AI Agent Says:")

    st.markdown(f"""
    <div style="
        background: linear-gradient(135deg, #667eea22 0%, #764ba222 100%);
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin: 1rem 0;
    ">
        {response.text}
    </div>
    """, unsafe_allow_html=True)

    # Footer
    st.markdown("---")
    st.markdown("""
    <p style="text-align: center; color: #888; font-size: 0.9rem;">
        🎬 Built by <strong style="color: #667eea;">Joya Biswas</strong> |
        Powered by Gemini AI & IMDb Dataset (85,000+ Movies)
    </p>
    """, unsafe_allow_html=True)
