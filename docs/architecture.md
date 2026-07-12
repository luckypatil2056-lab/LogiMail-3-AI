# Architecture Diagram

```mermaid
flowchart TD
    U[User] --> UI[HTML/CSS/JavaScript Dashboard]
    UI --> API[FastAPI Routes]
    API --> ES[Email Processing Service]
    ES --> C[Rule-based Classifier]
    ES --> X[Regex Entity Extractor]
    ES --> P[Priority Engine]
    ES --> S[Sentiment Analyzer]
    ES --> M[Missing Information Detector]
    ES --> A[Action Recommender]
    ES --> R[Reply Generator]
    ES --> REP[SQLAlchemy Repository]
    REP --> DB[(SQLite Database)]
    API --> AN[Analytics Service]
    AN --> DB
```
