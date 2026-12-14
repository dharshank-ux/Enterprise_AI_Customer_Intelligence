# API Documentation

## Enterprise AI Customer Intelligence API

### Base URL

http://127.0.0.1:8000

### 1. API Home

*Endpoint:* GET /api

Description: Checks the API home endpoint.

### 2. Health Check

*Endpoint:* GET /health

Description: Checks whether the backend API is running.

Expected response:

json
{
  "status": "healthy",
  "message": "API is running successfully"
}


### 3. Get Customers

*Endpoint:* GET /customers

Description: Returns customer information from the processed customer dataset.

Response includes:
- Customer ID
- Name
- Age
- Gender
- City
- Plan
- Monthly Spend
- Tenure
- Total Purchases
- Churn Status

### 4. Get Customer Insights

*Endpoint:* GET /insights

Description: Returns the generated AI customer insights report.

### 5. Get Recommendations

*Endpoint:* GET /recommendations

Description: Returns personalized customer recommendations and churn risk information.

### Testing

Run API tests using:

bash
python -m pytest tests/test_api.py -v


### Interactive API Documentation

Open the following URL while the server is running:

http://127.0.0.1:8000/docs