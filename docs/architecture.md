# Architecture

```mermaid
flowchart TD
    A["React dashboard"] --> B["FastAPI backend"]
    B --> C["JWT auth and RBAC"]
    B --> D["Upload and cleaning engine"]
    D --> E["PostgreSQL or SQLite"]
    E --> F["Analytics service"]
    E --> G["ML forecasting service"]
    F --> H["Smart insight generator"]
    G --> H
    H --> A
    E --> I["Power BI semantic model"]
    B --> J["PDF and Excel reports"]
    B --> K["Currency and weather APIs"]
```

## Data Flow

1. A user signs in and uploads a CSV or Excel workbook.
2. The cleaning engine standardizes columns, fixes missing values, removes duplicates, computes revenue/profit, and flags anomalies.
3. Cleaned transactions are persisted in SQL tables.
4. Analytics endpoints calculate KPIs, trends, regional performance, category mix, and customer rankings.
5. The ML service trains a lightweight linear regression model over monthly revenue and returns six-month forecasts.
6. The insight engine converts metrics into executive-friendly business observations.
7. Reports can be exported as PDF or Excel.
8. Power BI can connect directly to PostgreSQL using the SQL assets in `powerbi/`.

## Production Upgrade Ideas

- Replace SQLite with managed PostgreSQL.
- Store raw uploads in S3 or Azure Blob Storage.
- Move cleaning and forecasting into background jobs.
- Add OpenAI-powered narrative reports after KPI validation.
- Add row-level security for organization-level tenancy.
- Schedule daily ingestion and email reports.

