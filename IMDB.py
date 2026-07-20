import pandas as pd

from sklearn.metrics.pairwise import cosine_similarity

movies = pd.read_csv("movies.csv")
ratings = pd.read_csv("ratings.csv")

movie_matrix = ratings.pivot_table(
    index='userId',
    columns='movieId',
    values='rating'
)

movie_matrix = movie_matrix.fillna(0)

movie_similarity = cosine_similarity(movie_matrix.T)

movie_similarity_df = pd.DataFrame(
    movie_similarity,
    index=movie_matrix.columns,
    columns=movie_matrix.columns
)

def recommend_movie(movie_title, n=5):

    movie_id = movies[
        movies['title'].str.contains(movie_title, case=False)
    ]['movieId'].values[0]

    similar_movies = movie_similarity_df[movie_id]\
        .sort_values(ascending=False)
    
    similar_movies = similar_movies.iloc[1:n+1]

    result = movies[
        movies['movieId'].isin(similar_movies.index)
    ][['title', 'genres']]

    return result

print(recommend_movie("Toy story"))