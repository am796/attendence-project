# Attendance Management System

A two-tier web application built using Flask, MySQL and Docker.

## Technologies Used
- Python Flask
- MySQL 8.0
- Docker
- Docker Networking
- Docker Volumes

## Architecture
- Web container: Flask application
- Database container: MySQL
- Docker network: attendence-network
- Persistent storage: attendance_data

## Features
- Attendance management
- MySQL database integration
- Containerized application
- Persistent database storage

## Run the Project

Create Docker network:

docker network create attendence-network

Create volume:

docker volume create attendance_data

Start MySQL:

docker run -d \
--name db \
--network attendence-network \
-e MYSQL_ROOT_PASSWORD=root123 \
-e MYSQL_DATABASE=attendance_db \
-v attendance_data:/var/lib/mysql \
mysql:8.0

Start Flask:

docker run -d \
--name web \
--network attendence-network \
-p 5000:5000 \
-e DB_HOST=db \
-e DB_USER=root \
-e DB_PASSWORD=root123 \
-e DB_NAME=attendance_db \
YOUR_DOCKERHUB_USERNAME/attendance-app:v1

Open http://localhost:5000
