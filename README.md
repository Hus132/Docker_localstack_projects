# Python Docker App with Localstack

## 📖 Overview
This project demonstrates how to run a Dockerized Python web application locally and connect it to **Localstack**, a fully local AWS emulator.  

- The app is a simple Python “Hello World” web server.  
- Localstack emulates AWS services like S3, DynamoDB, etc., allowing testing without real AWS resources.  

---

## 🏗️ Architecture
```plaintext
+------------------+          +------------------+
|   Python App     |  --->    |   Localstack     |
| (Dockerized)     |          | (Fake AWS Cloud) |
+------------------+          +------------------+
           |                            |
       Exposed at                    Exposed at
 http://localhost:8000           http://localhost:4566

⚙️ Steps to Run
1. Ensure Localstack is running
bash

localstack start
Localstack services are available at http://127.0.0.1:4566.

2. Build the Docker image
bash

docker build -t python_new .

3. Run the Docker container
bash

docker run -p 5000:5000 \
  -e AWS_ENDPOINT_URL=http://host.docker.internal:4566 \
  hello-web

1) -p 5000:5000 → maps container port 5000 to host.

2) AWS_ENDPOINT_URL → tells the app to use Localstack instead of real AWS.

3) host.docker.internal → allows the container to reach Localstack on your machine.

4. Access the app
Open your browser:
👉 http://localhost:5000

The page should show a “Hello World” message and optionally list any S3 buckets in Localstack.

🛠️ Tech Stack
Python 3.9 (built-in HTTP server)

Docker

Localstack (AWS emulator)


