# Docker Cloning Practice

A beginner project for practising GitHub repositories, Git cloning, Docker image building, and container execution.

## Project files

- `app.py` — Flask web application.
- `requirements.txt` — Python dependencies.
- `Dockerfile` — Instructions used to build the Docker image.
- `.dockerignore` — Files excluded from the Docker build context.
- `.gitignore` — Files Git should ignore.

## Requirements

- A GitHub account
- Git installed
- Docker Desktop installed and running

## 1. Clone the repository

After uploading these files to a GitHub repository, open Git Bash and run:

```bash
git clone https://github.com/YOUR-USERNAME/docker-cloning-practice.git
cd docker-cloning-practice
```

Replace `YOUR-USERNAME` with your GitHub username.

## 2. Build the Docker image

Run this command from inside the project directory:

```bash
docker build -t docker-cloning-practice .
```

## 3. Run a container

```bash
docker run -d -p 5000:5000 --name docker-practice-container docker-cloning-practice
```

## 4. Test the application

Open a web browser and visit:

- http://localhost:5000
- http://localhost:5000/about

You should see the application's response.

## 5. Check the running container

```bash
docker ps
```

## 6. Stop and remove the container

```bash
docker stop docker-practice-container
docker rm docker-practice-container
```

## 7. Remove the image (optional)

```bash
docker rmi docker-cloning-practice
```

## Learning outcome

This project demonstrates how to:

1. Store project files in a GitHub remote repository.
2. Clone a remote repository using Git Bash.
3. Build a Docker image from a Dockerfile.
4. Run a container from the image.
5. Access an application running inside the container.
