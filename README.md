# 🎬 AI Movie Recommendation Agent

A simple conversational AI movie recommendation system built with Python, Streamlit, and Google Gemini AI.

## 🚀 What This Project Does

This is a beginner-friendly AI agent that recommends movies based on what you ask in natural language. Just type something like "I want a scary horror movie" or "recommend sci-fi films", and the AI will:

1. Search through 85,000+ movies from IMDb
2. Find the best matches for your request
3. Explain why each movie is perfect for you

## 🛠️ Technologies Used

- **Python** - Programming language
- **Streamlit** - Web framework for the UI
- **Pandas** - For handling the movie dataset
- **Google Gemini AI** - For intelligent movie explanations
- **IMDb Dataset** - 85,000+ movies with ratings and details

## 📦 Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd AIProject
```

2. Install required packages:
```bash
pip install streamlit pandas google-generativeai python-dotenv
```

3. Create a `.env` file and add your Gemini API key:
```
GEMINI_API_KEY=your_api_key_here
```

4. Download the IMDb dataset (IMDb-movies.csv) and place it in the project folder

## ▶️ How to Run

```bash
streamlit run 1.py
```

Then open your browser to `http://localhost:8501`

## 🎯 How It Works

### Step 1: Load Movie Data
- Reads 85,000+ movies from IMDb dataset
- Filters out fake movies (requires 10,000+ votes)
- Keeps only quality, well-known films

### Step 2: User Search
- User types what kind of movie they want
- System searches through titles, genres, and descriptions
- Finds top 5 best matches

### Step 3: AI Explanation
- Sends the results to Gemini AI
- AI explains why each movie is perfect for the user's request
- Shows personalized, friendly recommendations

## 📸 Screenshot

![AI Movie Agent](example.png)

## 🎓 What I Learned

- How to build a web app with Streamlit
- Working with large datasets using Pandas
- Integrating AI APIs (Google Gemini)
- Data cleaning and filtering techniques
- Creating a conversational AI agent

## 🔧 Key Features

✅ Natural language search (no need for exact keywords)  
✅ Filters out spam/fake movies  
✅ Shows ratings, cast, director, and plot  
✅ AI-powered explanations  
✅ Clean, user-friendly interface  

## 📝 Project Structure

```
AIProject/
│
├── 1.py                    # Main application code
├── IMDb-movies.csv         # Movie dataset (85,000+ movies)
├── .env                    # API key (not uploaded to GitHub)
├── .gitignore              # Files to ignore
└── README.md               # This file
```

## 🤝 Credits

Built by **Joya Biswas** as a beginner AI project  
Dataset: IMDb Movies  
AI: Google Gemini 3.1 Flash Lite

## 📄 License

This is a learning project - feel free to use and modify!
