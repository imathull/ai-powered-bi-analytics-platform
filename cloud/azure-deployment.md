# Azure Deployment Plan

## Target Services

| Service | Purpose |
| --- | --- |
| Azure App Service or Container Apps | Host backend and frontend |
| Azure Database for PostgreSQL | Managed database |
| Azure Blob Storage | Upload and report storage |
| Azure Key Vault | Secrets |
| Application Insights | Logs and monitoring |

## High-Level Steps

1. Build backend/frontend containers and push them to Azure Container Registry.
2. Create Azure Database for PostgreSQL.
3. Create Blob Storage containers for raw uploads and reports.
4. Configure app environment variables and Key Vault references.
5. Deploy with Azure Container Apps or App Service.
6. Connect Power BI to Azure PostgreSQL for dashboard publishing.

