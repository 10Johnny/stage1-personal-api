\# Stage 1 Personal API



This is a simple personal API built with Flask for HNG Stage 1.



\## Local Setup



1\. Clone the repository

2\. Create a virtual environment

3\. Activate the virtual environment

4\. Install dependencies

5\. Run the app



```bash

python -m venv venv

venv\\Scripts\\activate

pip install -r requirements.txt

python app.py
Endpoints

GET /



Returns:



{

&#x20; "message": "API is running"

}

GET /health



Returns:



{

&#x20; "message": "healthy"

}

GET /me



Returns:



{

&#x20; "name": "Ifeanyichukwu Onukwu",

&#x20; "email": "onu.ife11@gmail.com",

&#x20; "github": "https://github.com/10Johnny"

}

