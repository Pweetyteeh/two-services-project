# QUOTED — Words Worth Keeping

A containerised, two-service web application that delivers random inspirational quotes through a Flask API.

QUOTED demonstrates how two independent Python services communicate using Docker networking and environment-based configuration.

## Project Overview

QUOTED consists of two services:

- **Quotes API:** Provides random quotes in JSON format and supports category filtering.
- **Web Application:** Displays quotes through a simple, responsive interface and communicates with the API.

Both services run in separate Docker containers and communicate over a dedicated Docker network.

## Features

- Retrieve random quotes.
- Filter quotes by Motivation, Growth, Success and Wisdom.
- Copy quotes to the clipboard.
- Display quotes through a web interface.
- API health-check endpoint.
- Containerised services using Docker.
- Container-to-container communication using Docker DNS.
- API endpoint configured through an environment variable.

## Architecture

```text
                  User's Browser
                        |
                        | http://localhost:8000
                        |
                 +-------------+
                 | Web Service |
                 | Flask :8000 |
                 +-------------+
                        |
                        | QUOTES_URL
                        | http://quotes-api-container:5000/quote
                        |
              Docker Network
               quotes-network
                        |
                 +-------------+
                 | Quotes API  |
                 | Flask :5000 |
                 +-------------+
```

The web service communicates with the API using its container name, `quotes-api-container`, rather than a hard-coded IP address.

## Technologies Used

- Python
- Flask
- Requests
- HTML, CSS and JavaScript
- Docker
- Docker networking
- Git and GitHub

## Project Structure

```text
two-services-project/
├── quotes-api/
│   ├── app.py
│   ├── requirements.txt
│   └── Dockerfile
├── web/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── templates/
│       └── index.html
├── screenshots/
├── .gitignore
└── README.md
```

## Running the Project Locally with Docker

### Prerequisites

- Docker Desktop installed and running.
- Git installed.

### 1. Clone the repository

```bash
git clone https://github.com/Pweetyteeh/two-services-project.git
cd two-services-project
```

### 2. Build the API image

```bash
docker build -t quotes-api ./quotes-api
```

### 3. Build the web image

```bash
docker build -t quotes-web ./web
```

### 4. Create a Docker network

```bash
docker network create quotes-network
```

This network allows the two containers to communicate with each other.

### 5. Run the API container

```bash
docker run -d \
  --network quotes-network \
  -p 5000:5000 \
  --name quotes-api-container \
  quotes-api
```

### 6. Run the web container

```bash
docker run -d \
  --network quotes-network \
  -p 8000:8000 \
  -e QUOTES_URL=http://quotes-api-container:5000/quote \
  --name quotes-web-container \
  quotes-web
```

### 7. Open the application

Visit:

http://localhost:8000

The QUOTED website should now display quotes retrieved from the API container.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/quote` | Returns a random quote |
| `/quote?category=motivation` | Returns a quote from a selected category |
| `/quote?category=growth` | Returns a growth quote |
| `/quote?category=success` | Returns a success quote |
| `/quote?category=wisdom` | Returns a wisdom quote |
| `/health` | Checks API health |

## Environment Configuration

The web service uses an environment variable called `QUOTES_URL` to determine where the API is located.

Example:

```bash
QUOTES_URL=http://quotes-api-container:5000/quote
```

This keeps the API address configurable instead of hard-coding it into the application.

## Docker Networking

Both containers are connected to the same Docker network named `quotes-network`.

Docker provides internal DNS resolution, allowing the web container to locate the API using its container name.

This means the application does not need to depend on a fixed container IP address.

## Screenshots

### Project Structure

![Project Structure](screenshots/project-structure.png)

### API Response

![API Working](screenshots/api-working.png)

### Website Interface

![Website Design](screenshots/website-design.png)

### Running Containers

![Running Containers](screenshots/Running-Containers.PNG)

### Docker Network

![Docker Network](screenshots/docker-network.png)

## Key Learning Outcomes

Through this project, I practised:

- Building and running Docker images.
- Writing Dockerfiles for separate Python services.
- Running multiple containers independently.
- Creating and managing a custom Docker network.
- Understanding container-name-based communication.
- Passing configuration through environment variables.
- Connecting a frontend service to a backend API.
- Using Git and GitHub for version control.

## Future Improvements

- Add persistent quote storage.
- Introduce automated tests.
- Add Docker Compose for easier multi-container management.
- Improve API error handling and monitoring.

## Repository

[View the project on GitHub](https://github.com/Pweetyteeh/two-services-project)

---

**QUOTED — Words Worth Keeping**

A practical project exploring Python microservices and Docker container networking.

## Project Demo

Watch the project demonstration: [QUOTED – Words Worth Keeping](https://drive.google.com/file/d/1Pd_8FN28ryIcyY7diEkjj4ios4mrf9L5/view?usp=sharing)
