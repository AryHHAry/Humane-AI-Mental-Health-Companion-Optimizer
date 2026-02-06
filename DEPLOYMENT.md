# 🌐 Deployment Guide

## Humane AI Mental Health Companion Optimizer

Panduan deploy aplikasi ke berbagai platform hosting.

---

## Option 1: Streamlit Community Cloud (FREE)

### Prerequisites
- GitHub account
- Streamlit account (sign up at share.streamlit.io)

### Steps

1. **Push Code to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to https://share.streamlit.io
   - Click "New app"
   - Select your GitHub repo
   - Set:
     - Main file path: `app.py`
     - Python version: 3.9
   - Click "Deploy"

3. **Wait for Deployment** (usually 2-5 minutes)

4. **Access Your App**
   - URL will be: `https://YOUR_USERNAME-YOUR_REPO-main-app-xxx.streamlit.app`

### Limitations (Free Tier)
- 1 GB RAM
- Limited CPU
- App sleeps after inactivity
- Public access only

---

## Option 2: Heroku

### Prerequisites
- Heroku account
- Heroku CLI installed

### Additional Files Needed

**Procfile:**
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

**runtime.txt:**
```
python-3.9.16
```

### Steps

1. **Create Heroku App**
   ```bash
   heroku login
   heroku create your-app-name
   ```

2. **Add Files**
   - Create `Procfile` and `runtime.txt` as above

3. **Deploy**
   ```bash
   git add .
   git commit -m "Deploy to Heroku"
   git push heroku main
   ```

4. **Open App**
   ```bash
   heroku open
   ```

### Cost
- Free tier: Available but limited
- Hobby: $7/month
- Production: $25+/month

---

## Option 3: AWS EC2

### Prerequisites
- AWS account
- SSH key pair

### Steps

1. **Launch EC2 Instance**
   - AMI: Ubuntu 22.04 LTS
   - Instance type: t2.medium (minimum)
   - Security group: Allow HTTP (80), HTTPS (443), Custom TCP (8501)

2. **Connect via SSH**
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-public-ip
   ```

3. **Install Dependencies**
   ```bash
   sudo apt update
   sudo apt install python3-pip python3-venv -y
   
   # Clone your repo or upload files
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
   cd YOUR_REPO
   
   # Setup
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. **Run with PM2 (Process Manager)**
   ```bash
   sudo npm install -g pm2
   pm2 start "streamlit run app.py" --name mental-health-app
   pm2 save
   pm2 startup
   ```

5. **Setup Nginx Reverse Proxy** (Optional)
   ```bash
   sudo apt install nginx -y
   sudo nano /etc/nginx/sites-available/mental-health
   ```
   
   Add:
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           proxy_pass http://localhost:8501;
           proxy_http_version 1.1;
           proxy_set_header Upgrade $http_upgrade;
           proxy_set_header Connection 'upgrade';
           proxy_set_header Host $host;
           proxy_cache_bypass $http_upgrade;
       }
   }
   ```
   
   ```bash
   sudo ln -s /etc/nginx/sites-available/mental-health /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

6. **Setup SSL with Let's Encrypt** (Optional)
   ```bash
   sudo apt install certbot python3-certbot-nginx -y
   sudo certbot --nginx -d your-domain.com
   ```

### Cost
- t2.medium: ~$30/month
- t2.small: ~$15/month (minimum recommended)

---

## Option 4: Google Cloud Platform (GCP)

### Using Cloud Run (Serverless)

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.9-slim
   
   WORKDIR /app
   
   COPY requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   
   COPY . .
   
   EXPOSE 8080
   
   CMD streamlit run app.py --server.port=8080 --server.address=0.0.0.0
   ```

2. **Build and Deploy**
   ```bash
   gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/mental-health-app
   gcloud run deploy mental-health-app \
     --image gcr.io/YOUR_PROJECT_ID/mental-health-app \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated \
     --memory 2Gi
   ```

### Cost
- Pay-per-use
- ~$10-30/month for moderate traffic

---

## Option 5: Docker + DigitalOcean

### Create Dockerfile

```dockerfile
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY . .

# Expose Streamlit port
EXPOSE 8501

# Health check
HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

# Run Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Deploy to DigitalOcean

1. **Create Droplet**
   - Image: Docker
   - Size: Basic ($12/month minimum)

2. **SSH and Deploy**
   ```bash
   # Upload files or clone repo
   docker build -t mental-health-app .
   docker run -d -p 8501:8501 --name mental-health mental-health-app
   ```

3. **Setup Domain** (Optional)
   - Point domain to droplet IP
   - Setup SSL with Nginx + Certbot

### Cost
- $12-24/month depending on size

---

## Production Considerations

### 1. Environment Variables
Create `.env` file (don't commit!):
```
ENCRYPTION_KEY=your-secret-key
DATABASE_URL=your-db-url
API_KEY=your-api-key
```

Load in app:
```python
from dotenv import load_dotenv
import os

load_dotenv()
encryption_key = os.getenv('ENCRYPTION_KEY')
```

### 2. Database Integration
For persistent storage:
- PostgreSQL (recommended)
- MongoDB
- Firebase

### 3. Authentication
Implement user auth:
- Streamlit-authenticator
- Auth0
- Firebase Auth

### 4. Monitoring
Setup monitoring:
- Sentry (error tracking)
- Google Analytics
- Uptime monitoring (UptimeRobot)

### 5. Backups
Automate backups:
- Database backups (daily)
- User data exports
- Configuration backups

### 6. Security
- HTTPS only (SSL certificate)
- Rate limiting
- Input sanitization
- HIPAA compliance (for medical data)

### 7. Scaling
For high traffic:
- Load balancer
- Auto-scaling
- CDN for static assets
- Database read replicas

---

## Recommended Setup by Use Case

### Personal Use / Portfolio
- **Platform**: Streamlit Community Cloud
- **Cost**: FREE
- **Setup Time**: 5 minutes

### Pilot / Small Organization
- **Platform**: Heroku Hobby or DigitalOcean Basic
- **Cost**: $7-12/month
- **Setup Time**: 30 minutes

### Production / SMB
- **Platform**: AWS EC2 or GCP Cloud Run
- **Cost**: $30-100/month
- **Setup Time**: 2-4 hours
- **Features**: SSL, monitoring, backups

### Enterprise / B2B
- **Platform**: AWS ECS or GCP Kubernetes
- **Cost**: $500+/month
- **Setup Time**: 1-2 weeks
- **Features**: High availability, auto-scaling, HIPAA compliance

---

## Post-Deployment Checklist

- [ ] App accessible via URL
- [ ] SSL certificate active (HTTPS)
- [ ] All features working
- [ ] Error tracking setup
- [ ] Backups configured
- [ ] Monitoring active
- [ ] Domain configured (if applicable)
- [ ] Auth implemented (if needed)
- [ ] Terms of Service added
- [ ] Privacy Policy added
- [ ] GDPR compliance (if EU users)
- [ ] HIPAA compliance (if health data)

---

## Support

For deployment issues:
- Email: aryhharyanto@proton.me
- Include: Platform, error logs, deployment steps taken

---

**Ready to deploy?** Choose your platform and follow the steps above! 🚀
