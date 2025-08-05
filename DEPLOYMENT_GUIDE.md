# 🚀 Deployment Guide: IPL Match Win Predictor

This guide will help you deploy your IPL Match Win Predictor to both GitHub and Railway.com.

## 📋 Prerequisites

- GitHub account
- Railway.com account
- Git installed on your computer

## 🐙 **Step 1: Deploy to GitHub**

### 1.1 Initialize Git Repository
```bash
# Initialize git repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: IPL Match Win Predictor"

# Add remote repository (replace with your GitHub repo URL)
git remote add origin https://github.com/YOUR_USERNAME/ipl-match-predictor.git

# Push to GitHub
git branch -M main
git push -u origin main
```

### 1.2 Create GitHub Repository
1. Go to [GitHub.com](https://github.com)
2. Click "New repository"
3. Name it: `ipl-match-predictor`
4. Make it **Public** (for Railway deployment)
5. Don't initialize with README (we already have one)
6. Click "Create repository"

### 1.3 Push Your Code
After creating the repository, GitHub will show you the commands. Use these:
```bash
git remote add origin https://github.com/YOUR_USERNAME/ipl-match-predictor.git
git branch -M main
git push -u origin main
```

## 🚂 **Step 2: Deploy to Railway.com**

### 2.1 Connect Railway to GitHub
1. Go to [Railway.app](https://railway.app)
2. Sign up/Login with your GitHub account
3. Click "New Project"
4. Select "Deploy from GitHub repo"
5. Choose your `ipl-match-predictor` repository
6. Click "Deploy Now"

### 2.2 Configure Railway Settings
Railway will automatically detect that it's a Python app and use the `requirements.txt` file.

### 2.3 Set Environment Variables (Optional)
In Railway dashboard:
1. Go to your project
2. Click on "Variables" tab
3. Add any environment variables if needed

### 2.4 Deploy
Railway will automatically:
- Install dependencies from `requirements.txt`
- Use the `Procfile` to start the app
- Deploy your Streamlit app

## 🔧 **Configuration Files Created**

### `railway.json`
- Configures Railway deployment settings
- Specifies start command and health checks

### `Procfile`
- Tells Railway how to run your app
- Uses environment variable `$PORT` for the port

### `.gitignore`
- Excludes unnecessary files from Git
- Prevents committing sensitive data

## 🌐 **Access Your Deployed App**

### GitHub Repository
- URL: `https://github.com/YOUR_USERNAME/ipl-match-predictor`
- Contains all your source code

### Railway App
- URL: `https://your-app-name.railway.app`
- Live web application accessible worldwide

## 📱 **Features of Your Deployed App**

### ✅ **What Works**
- Complete IPL Match Win Predictor interface
- Team selection and match statistics input
- Real-time win probability predictions
- Beautiful visualizations and charts
- Responsive design for all devices
- Match analysis and historical data

### 🎯 **Benefits of Deployment**
- **Global Access**: Anyone can use your app from anywhere
- **No Local Setup**: Users don't need to install anything
- **Professional**: Looks like a real web application
- **Scalable**: Can handle multiple users simultaneously
- **Always Available**: Runs 24/7

## 🔄 **Updating Your App**

### To update the deployed app:
```bash
# Make your changes to the code
git add .
git commit -m "Update: [describe your changes]"
git push origin main
```

Railway will automatically redeploy when you push to GitHub!

## 🛠️ **Troubleshooting**

### Common Issues:

1. **Railway Build Fails**
   - Check that all dependencies are in `requirements.txt`
   - Ensure `app.py` is the main file

2. **App Not Starting**
   - Check Railway logs in the dashboard
   - Verify the `Procfile` is correct

3. **Port Issues**
   - Railway automatically sets the `$PORT` environment variable
   - The `Procfile` handles this automatically

## 📞 **Support**

If you encounter issues:
1. Check Railway logs in the dashboard
2. Verify all files are committed to GitHub
3. Ensure `requirements.txt` contains all dependencies

## 🎉 **Success!**

Once deployed, your IPL Match Win Predictor will be:
- **Live on the web** at your Railway URL
- **Source code available** on GitHub
- **Accessible worldwide** to cricket fans
- **Professional and polished** interface

---

**🏏 Your IPL Match Win Predictor is now a real web application!** 