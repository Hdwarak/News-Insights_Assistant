# Opening in IntelliJ IDEA

## Quick Start

1. **Extract the ZIP file**
   ```bash
   unzip news-insight-assistant.zip
   ```

2. **Open in IntelliJ IDEA**
   - File → Open
   - Navigate to `news-insight-assistant` folder
   - Click "OK"

3. **IntelliJ will detect**:
   - Python projects (backend, ai-service)
   - Node.js project (frontend)
   - Docker configurations

## Recommended IntelliJ Plugins

Install these for the best experience:

### Essential:
- **Python** (if using IntelliJ Ultimate)
- **JavaScript and TypeScript**
- **Docker**
- **Database Tools and SQL**

### Optional but Helpful:
- **React Buddy**
- **.env files support**
- **Markdown**

## Project Structure in IntelliJ

After opening, you should see:

```
news-insight-assistant/
├── 📁 backend/          (Python module)
├── 📁 ai-service/       (Python module)
├── 📁 frontend/         (Node.js module)
├── 📄 docker-compose.yml
└── 📄 .env.example
```

## Setting Up Each Module

### Backend (Python)

1. **Configure Python Interpreter**:
   - Right-click `backend` folder → Mark Directory as → Sources Root
   - File → Project Structure → Modules → Add Python Facet
   - Set Python interpreter (3.11+)

2. **Install Dependencies**:
   ```bash
   cd backend
   pip install -r requirements.txt
   ```

### AI Service (Python)

1. **Configure Python Interpreter**:
   - Right-click `ai-service` folder → Mark Directory as → Sources Root
   - Use same Python interpreter as backend

2. **Install Dependencies**:
   ```bash
   cd ai-service
   pip install -r requirements.txt
   ```

### Frontend (React/TypeScript)

1. **IntelliJ automatically detects** `package.json`

2. **Install Dependencies**:
   ```bash
   cd frontend
   npm install
   ```

## Running from IntelliJ

### Option 1: Docker Compose (Recommended)

1. **Right-click** `docker-compose.yml`
2. **Select**: Run 'docker-compose.yml'
3. IntelliJ will show all services in the Services panel

### Option 2: Individual Services

**Backend**:
- Create Run Configuration
- Script: `uvicorn`
- Parameters: `main:app --reload --port 8000`
- Working directory: `backend/`

**AI Service**:
- Create Run Configuration
- Script: `python`
- Parameters: `service.py`
- Working directory: `ai-service/`

**Frontend**:
- Create Run Configuration (npm)
- Command: `start`
- Working directory: `frontend/`

## Environment Variables in IntelliJ

1. **Create .env file**:
   ```bash
   cp .env.example .env
   ```

2. **Edit .env** with your keys:
   ```env
   NEWS_API_KEY=your_key_here
   OPENAI_API_KEY=your_key_here
   ```

3. **For run configurations**:
   - Edit Configuration → Environment Variables
   - Load from file: `.env`

## Debugging in IntelliJ

### Backend/AI Service (Python):
- Set breakpoints in `.py` files
- Use IntelliJ's Python debugger
- Debug run configuration instead of normal run

### Frontend (React):
- Set breakpoints in `.tsx` files
- Use browser DevTools for runtime debugging
- IntelliJ supports Chrome debugging integration

## Terminal Commands in IntelliJ

Open Terminal panel (Alt+F12 / Option+F12):

```bash
# Start everything with Docker
./start.sh

# Or individual services
cd backend && uvicorn main:app --reload
cd ai-service && python service.py
cd frontend && npm start

# View logs
docker-compose logs -f
```

## IntelliJ Database Tools

1. **Open Database panel** (View → Tool Windows → Database)
2. **Add PostgreSQL Data Source**:
   - Host: localhost
   - Port: 5432
   - Database: newsdb
   - User: newsuser
   - Password: newspass
3. **Test Connection** and **Apply**

Now you can:
- View tables
- Run SQL queries
- Inspect data
- Use SQL console

## Code Navigation Tips

### Useful Shortcuts:
- `Ctrl+N` / `Cmd+O` - Find class
- `Ctrl+Shift+N` / `Cmd+Shift+O` - Find file
- `Ctrl+B` / `Cmd+B` - Go to definition
- `Alt+F7` / `Option+F7` - Find usages
- `Ctrl+Shift+F` / `Cmd+Shift+F` - Find in files

### Project-Specific:
- **Backend API**: Start at `backend/main.py`
- **AI Logic**: Check `ai-service/assistant.py`
- **Frontend App**: Begin at `frontend/src/App.tsx`
- **Database**: See `backend/init.sql`

## Git Integration

Initialize Git repository:
```bash
cd news-insight-assistant
git init
git add .
git commit -m "Initial commit: News Insight Assistant"
```

IntelliJ will automatically detect the Git repository.

## Common Issues

### Python Interpreter Not Found:
- File → Project Structure → SDKs
- Add Python SDK (3.11+)
- Apply to modules

### Node.js Not Detected:
- Settings → Languages & Frameworks → Node.js
- Set Node interpreter path
- Enable Node.js integration

### Docker Not Working:
- Preferences → Build, Execution, Deployment → Docker
- Add Docker connection
- Test connection

## Pro Tips

1. **Use IntelliJ's TODO panel** to see all TODOs in code
2. **Enable Auto-Import** for Python and TypeScript
3. **Use Local History** (right-click file) for quick backups
4. **Split Editor** to view multiple files side-by-side
5. **Use Services panel** to manage Docker containers

## Ready to Code!

Your project is now set up in IntelliJ IDEA. You can:
- ✅ Edit code with full IDE support
- ✅ Run and debug services
- ✅ Manage Docker containers
- ✅ Query database
- ✅ Use Git integration
- ✅ Access all documentation

**Recommended Start**: Open `GETTING_STARTED.md` in IntelliJ for next steps!
