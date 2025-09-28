import streamlit as st
import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import CountVectorizer

def recommend(title, books, count_matrix, top_n=5):
    try:
        idx = books[books['title'] == title].index[0]
    except IndexError:
        return f"Book '{title}' not found in dataset."

    sim_scores = cosine_similarity(count_matrix[idx], count_matrix).flatten()
    sim_indices = sim_scores.argsort()[-top_n-1:][::-1][1:]
    return books.iloc[sim_indices][['title','average_rating', 'image_url']]

books_list = pickle.load(open('books.pkl','rb'))

books = pd.DataFrame(books_list)
books_unique = books.drop_duplicates(subset='title').reset_index(drop=True)
cv = CountVectorizer(max_features=5000, stop_words='english')
count_matrix = cv.fit_transform(books_unique['tags_str'].fillna(''))

st.title('Book Recommender System')

selected_book_name = st.selectbox(
    'Which movie do you like',
    books_unique['title'].values
)

if st.button('Recommend'):
    dataframe = recommend(selected_book_name,books_unique,count_matrix,5)
    
    for i, col in enumerate(st.columns(len(dataframe))):
      col.text(dataframe['title'].iloc[i])
      col.text(f"Rating: {dataframe['average_rating'].iloc[i]}")
      col.image(dataframe['image_url'].iloc[i])

