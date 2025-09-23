import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

class ContentBasedRecommender:
    def __init__(self, csv_file):
        self.books = pd.read_csv(csv_file)
        self.tfidf_matrix = None
        self.cosine_sim = None
        self.indices = None
        self._prepare()

    def _prepare(self):
        
        self.books['genre'] = self.books['genre'].fillna('').str.lower()

        
        self.books['title_lower'] = self.books['title'].str.lower()

        
        tfidf = TfidfVectorizer(token_pattern=r"(?u)\b\w+\b")
        self.tfidf_matrix = tfidf.fit_transform(self.books['genre'])

        
        self.cosine_sim = linear_kernel(self.tfidf_matrix, self.tfidf_matrix)

        
        self.indices = pd.Series(self.books.index, index=self.books['title_lower']).drop_duplicates()

    def recommend(self, title, top_n=5):
        idx = self.indices.get(title.lower())
        if idx is None:
            return [f"Book '{title}' not found in the dataset."]

        sim_scores = list(enumerate(self.cosine_sim[idx]))
        sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)

        sim_scores = [s for s in sim_scores if s[1] > 0]

        top_indices = [i[0] for i in sim_scores[1:top_n+1]]

        return self.books['title'].iloc[top_indices].tolist()
