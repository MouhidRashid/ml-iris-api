# QUICK REFERENCE GUIDE
# ML API Docker Deployment Assignment

## 📋 Assignment Overview
Build a complete ML API deployment pipeline using Docker:
1. Train ML model (Iris dataset - Decision Tree)
2. Create Flask API with prediction endpoints
3. Containerize with Docker
4. Deploy to Docker Hub
5. Pull and run from Docker Hub

## 🚀 Quick Start (5 Steps)

```bash
# Step 1: Train the model
python train_model.py

# Step 2: Build Docker image
docker build -t ml-iris-api:latest .

# Step 3: Run container locally
docker run -d -p 5000:5000 --name iris-container ml-iris-api:latest

# Step 4: Push to Docker Hub
docker login
docker tag ml-iris-api:latest <username>/ml-iris-api:latest
docker push <username>/ml-iris-api:latest

# Step 5: Pull and run from Docker Hub
docker pull <username>/ml-iris-api:latest
docker run -d -p 5000:5000 <username>/ml-iris-api:latest
```

## 📊 Project Details

| Component | Details |
|-----------|---------|
| **ML Model** | Decision Tree Classifier |
| **Dataset** | Iris (150 samples, 4 features) |
| **Accuracy** | ~96% |
| **API Framework** | Flask |
| **API Port** | 5000 |
| **Container Size** | ~250MB |
| **Base Image** | python:3.10-slim |
| **Python Version** | 3.10 |

## 🔌 API Endpoints

### 1. Health Check
```bash
GET /health
Response: {"status": "healthy", "model_loaded": true}
```

### 2. Predictions
```bash
POST /predict
Body: {"features": [5.1, 3.5, 1.4, 0.2]}
Response: {"prediction": "setosa", "confidence": 0.95, ...}
```

### 3. Model Information
```bash
GET /model-info
Response: {"model_type": "Decision Tree", "classes": ["setosa", ...]}
```

## 📁 Project Files

```
├── train_model.py           # ML model training
├── app.py                   # Flask API
├── requirements.txt         # Dependencies
├── Dockerfile              # Docker configuration
├── .dockerignore           # Docker exclusions
├── .gitignore              # Git exclusions
├── models/                 # Trained models
│   ├── iris_model.pkl
│   ├── feature_names.pkl
│   └── target_names.pkl
├── test_api.py             # API testing script
├── run_commands.ps1        # PowerShell automation
├── API_EXAMPLES.md         # API usage examples
├── EXECUTED_COMMANDS.txt   # All commands
└── README.md               # Full documentation
```

## ✅ Testing Checklist

- [ ] Model trains successfully with ~96% accuracy
- [ ] Flask API starts without errors
- [ ] Health endpoint returns status 200
- [ ] Prediction endpoint returns correct predictions
- [ ] Docker image builds successfully
- [ ] Container runs and API is accessible
- [ ] Docker push completes successfully
- [ ] Docker pull works correctly
- [ ] Pulled image runs successfully

## 🐛 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| Port 5000 in use | `docker run -p 5001:5000 ...` |
| Docker not found | Install Docker Desktop |
| Auth failed | `docker logout` then `docker login` |
| Model not found | Ensure `models/` directory exists |
| Container won't start | Check logs: `docker logs [id]` |
| API not responding | Wait 5 seconds, container needs startup time |

## 📸 Screenshots Needed

1. ✅ Model training output
2. ✅ `docker build` command
3. ✅ `docker images` output
4. ✅ `docker ps` (running container)
5. ✅ `docker push` success
6. ✅ `docker pull` success
7. ✅ Prediction API response
8. ✅ All commands executed

## 🔗 Important Links

- **Docker Hub**: https://hub.docker.com/
- **Docker Documentation**: https://docs.docker.com/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **scikit-learn**: https://scikit-learn.org/

## 💾 Submission Files

1. **GitHub Repository** (with .gitignore excluding Docker images)
   - Source code only (no .tar files, no docker images)
   
2. **Docker Hub Repository**
   - URL: `https://hub.docker.com/r/<username>/ml-iris-api`

3. **Documentation**
   - README.md
   - EXECUTED_COMMANDS.txt
   - API_EXAMPLES.md

## 📝 Notes

- ⚠️ Don't push Docker images to GitHub
- ⚠️ Use .gitignore to exclude *.tar, *.tar.gz
- ✅ Model is lightweight (~5MB)
- ✅ Runs on any machine with Docker
- ✅ No GPU required
- ✅ Perfect for learning containerization

## 🎯 Key Concepts Demonstrated

✓ Machine Learning basics (training, model persistence)
✓ RESTful API design (HTTP methods, JSON)
✓ Docker fundamentals (image, container, registry)
✓ CI/CD concepts (build, deploy, distribute)
✓ Best practices (lightweight images, .dockerignore)

## 🚦 Step-by-Step Execution

```
1. python train_model.py          → Model trained
   └─ Output: models/iris_model.pkl

2. pip install -r requirements.txt → Dependencies ready
   └─ Flask, numpy, scikit-learn

3. docker build -t ml-iris-api    → Image built
   └─ Output: ml-iris-api:latest

4. docker run -d -p 5000:5000     → Container running
   └─ API accessible at localhost:5000

5. docker tag & docker push       → Image on Docker Hub
   └─ Available globally

6. docker pull & docker run       → Running from Docker Hub
   └─ Same application, different source
```

## 📞 Quick Command Reference

| Task | Command |
|------|---------|
| Train model | `python train_model.py` |
| Build image | `docker build -t ml-iris-api:latest .` |
| Run container | `docker run -d -p 5000:5000 --name iris-container ml-iris-api:latest` |
| Check health | `curl http://localhost:5000/health` |
| Make prediction | `curl -X POST http://localhost:5000/predict -H "Content-Type: application/json" -d '{"features": [5.1, 3.5, 1.4, 0.2]}'` |
| Login to Docker Hub | `docker login` |
| Tag image | `docker tag ml-iris-api:latest <username>/ml-iris-api:latest` |
| Push to Docker Hub | `docker push <username>/ml-iris-api:latest` |
| Pull from Docker Hub | `docker pull <username>/ml-iris-api:latest` |
| Stop container | `docker stop iris-container` |
| View logs | `docker logs iris-container` |

## 🎓 Learning Outcomes

After completing this assignment, you will understand:
- How to build and train ML models
- How to expose models as APIs
- Docker image creation and optimization
- Container lifecycle management
- Docker Hub registry usage
- Building reproducible environments
- DevOps and deployment concepts

---

**Ready to start?** Begin with `python train_model.py` and follow the Quick Start guide!
