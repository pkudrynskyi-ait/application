# Test Application

A simple Dockerized Python (Flask) web application for testing EC2 deployments.

## Local development

```bash
# Build
docker build -t test-app .

# Run
docker run -p 8080:8080 test-app
```

Open http://localhost:8080

---

## Deploy on EC2

### 1. Install Docker

```bash
sudo yum update -y                          # Amazon Linux 2023
sudo yum install -y docker
sudo systemctl enable --now docker
sudo usermod -aG docker ec2-user
newgrp docker
```

### 2. Copy the application

From your local machine:

```bash
scp -i your-key.pem -r . ec2-user@<EC2_PUBLIC_IP>:~/app
```

Or clone from git on the instance:

```bash
git clone <repo-url> app
cd app
```

### 3. Build and run

```bash
cd ~/app
docker build -t test-app .
docker run -d \
  --name test-app \
  --restart unless-stopped \
  -p 80:8080 \
  -e APP_ENV=production \
  test-app
```

The app will be available at `http://<EC2_PUBLIC_IP>`.

### Useful commands

```bash
# View logs
docker logs -f test-app

# Stop
docker stop test-app

# Remove
docker rm test-app

# Rebuild and restart
docker stop test-app && docker rm test-app
docker build -t test-app .
docker run -d --name test-app --restart unless-stopped -p 80:8080 test-app
```

### Health check

```bash
curl http://localhost/health
```
