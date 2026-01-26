# Learning Path: Building a FastAPI Application Step by Step

This project is organized into 10 incremental steps, each building upon the previous one. Each step is a **complete, runnable system** that teaches you specific concepts.

## 📚 Learning Philosophy

- **Learn Slowly**: Each step introduces only a few new concepts
- **Build Incrementally**: Each step is a working system you can run and test
- **Understand Deeply**: Each step has detailed explanations and examples
- **Practice Hands-On**: Run each step, modify it, experiment with it

## 🗂️ Step Overview

### Step 1: Basic FastAPI Application
**Location**: `step-1-basic-fastapi/`

**What You Learn:**
- How to create a FastAPI application
- How to define basic routes
- How to run a FastAPI server

**Key Files:**
- `main.py` - Basic FastAPI app with two routes

**Run It:**
```bash
cd step-1-basic-fastapi
pip install -r requirements.txt
python main.py
```

---

### Step 2: Configuration Management
**Location**: `step-2-with-config/`

**What You Learn:**
- How to use Pydantic Settings for configuration
- How to load settings from environment variables
- How to organize configuration in a separate module

**What's New:**
- `config/` folder with `settings.py`
- Configuration loaded from environment variables

**Run It:**
```bash
cd step-2-with-config
pip install -r requirements.txt
python main.py
```

---

### Step 3: Ollama Service Integration
**Location**: `step-3-with-ollama/`

**What You Learn:**
- How to create a service class
- How to make async HTTP requests
- How to integrate with external APIs (Ollama)
- How to handle service lifecycle

**What's New:**
- `services/ollama_service.py` - Service to interact with Ollama
- Ollama configuration in settings
- Health check endpoint for Ollama
- Endpoints to list models and generate text

**Prerequisites:**
- Ollama installed and running
- At least one model downloaded: `ollama pull llama2`

**Run It:**
```bash
cd step-3-with-ollama
pip install -r requirements.txt
python main.py
```

---

### Step 4: ETL Service for Excel Processing
**Location**: `step-4-with-etl/`

**What You Learn:**
- How to process Excel files with pandas
- How to implement ETL (Extract, Transform, Load) pipeline
- How to handle file uploads in FastAPI
- How to validate files before processing

**What's New:**
- `services/etl_service.py` - ETL service for Excel processing
- File upload endpoint
- File metadata endpoint
- File processing endpoint

**Run It:**
```bash
cd step-4-with-etl
pip install -r requirements.txt
python main.py
```

---

### Step 5: MCP Server
**Location**: `step-5-with-mcp/`

**What You Learn:**
- How to create a context management system
- How to implement CRUD operations for context storage
- How to design a simple in-memory data store

**What's New:**
- `mcp/server.py` - MCP server for context management
- Endpoints to store, get, list, and delete contexts
- Health check for MCP server

**Run It:**
```bash
cd step-5-with-mcp
pip install -r requirements.txt
python main.py
```

---

### Step 6: Organized Routes
**Location**: `step-6-with-routes/`

**What You Learn:**
- How to use APIRouter to organize routes
- How to separate routes into different modules
- How to include routers in the main app
- Better code organization patterns

**What's New:**
- `api/` folder with `routes.py`
- Routes organized using APIRouter
- Routes included with prefix and tags

**Run It:**
```bash
cd step-6-with-routes
pip install -r requirements.txt
python main.py
```

---

### Step 7: Error Handling and Middleware
**Location**: `step-7-with-error-handling/`

**What You Learn:**
- How to create custom exceptions
- How to handle exceptions globally
- How to add middleware (CORS)
- How to return proper error responses

**What's New:**
- `utils/exceptions.py` - Custom exception classes
- Global exception handler
- CORS middleware
- Error handling in routes

**Run It:**
```bash
cd step-7-with-error-handling
pip install -r requirements.txt
python main.py
```

---

### Step 8: File Upload Functionality
**Location**: `step-8-with-file-upload/`

**What You Learn:**
- How to handle file uploads in FastAPI
- How to validate file types and sizes
- How to save uploaded files
- How to handle file upload errors

**What's New:**
- File upload endpoint with validation
- File type and size validation
- File storage in uploads directory

**Run It:**
```bash
cd step-8-with-file-upload
pip install -r requirements.txt
python main.py
```

---

### Step 9: Context Management Features
**Location**: `step-9-with-context/`

**What You Learn:**
- How to integrate multiple services (ETL + MCP)
- How to process files and store results in context
- How to retrieve and manage context data
- Service composition patterns

**What's New:**
- Integration of ETL service with MCP server
- Endpoint to process Excel and store in context
- Context retrieval and listing endpoints
- Combined service workflows

**Run It:**
```bash
cd step-9-with-context
pip install -r requirements.txt
python main.py
```

---

### Step 10: Complete System
**Location**: `step-10-complete/`

**What You Learn:**
- How all components work together
- Production-ready application structure
- Structured logging
- Complete error handling
- Service lifecycle management
- Integration patterns

**What's Included:**
- ✅ FastAPI application with proper structure
- ✅ Configuration management
- ✅ Structured logging (structlog)
- ✅ Error handling and custom exceptions
- ✅ CORS middleware
- ✅ Ollama service integration
- ✅ ETL service for Excel processing
- ✅ MCP server for context management
- ✅ All API routes organized
- ✅ Service lifecycle (startup/shutdown)
- ✅ Health checks for all services

**Run It:**
```bash
cd step-10-complete
pip install -r requirements.txt
python main.py
```

---

## 🎯 How to Use This Learning Path

### Recommended Approach

1. **Start with Step 1**
   - Read the README
   - Run the code
   - Understand what each line does
   - Experiment with modifications

2. **Move to Step 2**
   - Compare with Step 1
   - See what's new
   - Understand the new concepts
   - Run and test

3. **Continue Step by Step**
   - Don't rush
   - Make sure you understand each step before moving on
   - Experiment and modify code
   - Break things and fix them

4. **Reach Step 10**
   - You'll have a complete understanding
   - You can build similar systems
   - You can extend and modify

### Tips for Learning

- **Read the README** in each step folder
- **Run the code** and see it work
- **Modify the code** to see what happens
- **Break things** and learn to fix them
- **Compare steps** to see what changed
- **Ask questions** and experiment

### Testing Each Step

Each step is a complete, runnable system. To test:

1. Navigate to the step folder
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python main.py`
4. Open browser: http://localhost:8000
5. Check API docs: http://localhost:8000/docs
6. Test the endpoints

## 📖 Concepts Covered

By the end of all 10 steps, you'll understand:

1. **FastAPI Basics**
   - Creating applications
   - Defining routes
   - Request/response handling

2. **Configuration Management**
   - Environment variables
   - Pydantic Settings
   - Type-safe configuration

3. **Service Layer Pattern**
   - Creating service classes
   - Async operations
   - External API integration

4. **Data Processing**
   - ETL pipelines
   - File handling
   - Data transformation

5. **Context Management**
   - In-memory storage
   - CRUD operations
   - Data persistence patterns

6. **Code Organization**
   - Modular structure
   - Separation of concerns
   - Router organization

7. **Error Handling**
   - Custom exceptions
   - Global handlers
   - Proper HTTP status codes

8. **Middleware**
   - CORS configuration
   - Request/response processing

9. **Logging**
   - Structured logging
   - Log levels
   - Contextual information

10. **Production Patterns**
    - Service lifecycle
    - Health checks
    - Complete system architecture

## 🚀 Next Steps After Completing

Once you've completed all 10 steps:

1. **Modify and Extend**
   - Add new features
   - Change existing functionality
   - Experiment with different patterns

2. **Build Your Own**
   - Use what you learned
   - Create your own API
   - Apply the patterns

3. **Deploy**
   - Learn about deployment
   - Use Docker
   - Deploy to cloud platforms

4. **Learn More**
   - Database integration
   - Authentication
   - Testing
   - Performance optimization

## 📝 Notes

- Each step folder is **independent** and **runnable**
- You can skip steps if you're already familiar with concepts
- Each step builds on previous ones, but can be understood standalone
- All code is **commented** and **documented**
- README files explain **what**, **why**, and **how**

## 🎓 Learning Resources

- FastAPI Documentation: https://fastapi.tiangolo.com/
- Pydantic Documentation: https://docs.pydantic.dev/
- Ollama Documentation: https://ollama.ai/
- Pandas Documentation: https://pandas.pydata.org/

---

**Happy Learning! 🎉**

Take your time, experiment, and most importantly - have fun building!

