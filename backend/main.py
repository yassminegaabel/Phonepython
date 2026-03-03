from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

# Création app
app = FastAPI()

# Autoriser Angular (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"], # حدد رابط Angular بدلاً من "*"
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modèle Article
class Article(BaseModel):
    id: int
    name: str
    price: float
    description: str

# Fake database (liste)
articles = [
    {"id": 1, "name": "Coque iPhone", "price": 25, "description": "Silicone"},
    {"id": 2, "name": "Chargeur Samsung", "price": 40, "description": "Original"}
]

# ===============================
# READ ALL
# ===============================
@app.get("/articles")
def get_articles():
    return articles


# ===============================
# READ ONE
# ===============================
@app.get("/articles/{article_id}")
def get_article(article_id: int):
    for article in articles:
        if article["id"] == article_id:
            return article
    raise HTTPException(status_code=404, detail="Article non trouvé")


# ===============================
# CREATE
# ===============================
@app.post("/articles")
def add_article(article: Article):
    articles.append(article.dict())
    return {"message": "Article ajouté"}


# ===============================
# UPDATE
# ===============================
@app.put("/articles/{article_id}")
def update_article(article_id: int, updated_article: Article):
    for index, article in enumerate(articles):
        if article["id"] == article_id:
            articles[index] = updated_article.dict()
            return {"message": "Article modifié"}
    raise HTTPException(status_code=404, detail="Article non trouvé")


# ===============================
# DELETE
# ===============================
@app.delete("/articles/{article_id}")
def delete_article(article_id: int):
    for index, article in enumerate(articles):
        if article["id"] == article_id:
            articles.pop(index)
            return {"message": "Article supprimé"}
    raise HTTPException(status_code=404, detail="Article non trouvé")