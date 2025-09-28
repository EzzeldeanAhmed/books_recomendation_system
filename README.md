# 📚 Book Recommendation System  

A **content-based book recommender system** built with **Python, Pandas, Scikit-learn, and Streamlit**.  
This project demonstrates how **data analytics, feature engineering, and machine learning techniques** can be applied to recommend books similar to a selected title.  

The system uses a dataset of **10,000+ books** from Goodreads, including metadata such as:  
- 📖 Book titles  
- ✍️ Authors  
- ⭐ Average ratings  
- 🏷️ Tags and genres  

## 🚀 Features  
- Interactive **Streamlit web app**  
- 🔍 Search & select any book from a dropdown list  
- 🤖 Get **top 5 recommended books** instantly  
- 📊 Uses **CountVectorizer + Cosine Similarity** for content-based filtering  
- 🖼️ Displays book **covers, titles, authors, and ratings** in a professional card layout  

## 🛠️ Tech Stack  
- **Python** (pandas, numpy, scikit-learn)  
- **Streamlit** (for interactive UI)  
- **Pickle** (for model persistence)  
- **Git & GitHub** (for version control)  

## 📊 Data Analytics Perspective  
This project highlights key **data analytics skills**:  
- **Data cleaning & preprocessing**: handled duplicates, missing values, and merged multiple datasets (books, ratings, tags).  
- **Feature engineering**: combined tags + author names into a unified representation for recommendations.  
- **Vectorization**: transformed text features using **CountVectorizer**.  
- **Similarity metrics**: applied **cosine similarity** to compute book-to-book closeness.  
- **Visualization**: interactive dashboard to explore recommendations.  

## 🎯 Use Cases  
- Personalized book suggestions for readers  
- Baseline recommender system for online bookstores  
- Educational example for learning **data analytics + ML pipelines**  

## ✨ Future Improvements  
- 🔮 Hybrid model (combine content-based + collaborative filtering)  
- 📈 More advanced NLP (TF-IDF, word embeddings, transformers)  
- 🌍 Deploy on **Streamlit Cloud / Hugging Face Spaces** for global access  
