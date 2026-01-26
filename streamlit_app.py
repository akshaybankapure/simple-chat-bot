"""
Streamlit UI for Simple Chat Bot API

Run with: streamlit run streamlit_app.py
"""

import streamlit as st
import requests
import json
from pathlib import Path
from typing import Dict, List, Optional, Any
import pandas as pd
from io import BytesIO

# Configuration
API_BASE_URL = "http://localhost:8000/api/v1"

# Page configuration
st.set_page_config(
    page_title="Simple Chat Bot API",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .status-healthy {
        color: #28a745;
        font-weight: bold;
    }
    .status-unhealthy {
        color: #dc3545;
        font-weight: bold;
    }
    .metric-card {
        background-color: #f8f9fa;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    </style>
""", unsafe_allow_html=True)


def check_api_health() -> Dict[str, Any]:
    """Check API health status."""
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            return {"status": "healthy", "data": response.json()}
        return {"status": "unhealthy", "error": f"Status code: {response.status_code}"}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def check_ollama_health() -> Dict[str, Any]:
    """Check Ollama connection."""
    try:
        response = requests.get(f"{API_BASE_URL}/health/ollama", timeout=10)
        if response.status_code == 200:
            return {"status": "connected", "data": response.json()}
        return {"status": "disconnected", "error": response.json().get("detail", "Unknown error")}
    except Exception as e:
        return {"status": "error", "error": str(e)}


def get_ollama_models() -> List[Dict[str, Any]]:
    """Get list of available Ollama models."""
    try:
        response = requests.get(f"{API_BASE_URL}/ollama/models", timeout=10)
        if response.status_code == 200:
            return response.json().get("models", [])
        return []
    except Exception as e:
        st.error(f"Error fetching models: {str(e)}")
        return []


def generate_text(prompt: str, model: Optional[str] = None, system: Optional[str] = None, 
                  temperature: float = 0.7) -> Dict[str, Any]:
    """Generate text using Ollama."""
    try:
        payload = {
            "prompt": prompt,
            "temperature": temperature,
        }
        if model:
            payload["model"] = model
        if system:
            payload["system"] = system
        
        response = requests.post(
            f"{API_BASE_URL}/ollama/generate",
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error generating text: {str(e)}")
        return {}


def chat_with_ollama(messages: List[Dict[str, str]], model: Optional[str] = None, 
                     temperature: float = 0.7) -> Dict[str, Any]:
    """Chat with Ollama."""
    try:
        payload = {
            "messages": messages,
            "temperature": temperature,
        }
        if model:
            payload["model"] = model
        
        response = requests.post(
            f"{API_BASE_URL}/ollama/chat",
            json=payload,
            timeout=120
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error chatting: {str(e)}")
        return {}


def upload_excel_file(file) -> Dict[str, Any]:
    """Upload Excel file to API."""
    try:
        files = {"file": (file.name, file.getvalue(), "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")}
        response = requests.post(
            f"{API_BASE_URL}/etl/upload",
            files=files,
            timeout=60
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error uploading file: {str(e)}")
        return {}


def get_file_metadata(filename: str) -> Dict[str, Any]:
    """Get metadata for uploaded file."""
    try:
        response = requests.get(f"{API_BASE_URL}/etl/metadata/{filename}", timeout=30)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error getting metadata: {str(e)}")
        return {}


def process_excel_file(filename: str, sheet_name: Optional[str] = None, 
                      chunked: bool = True) -> Dict[str, Any]:
    """Process Excel file through ETL pipeline."""
    try:
        params = {"chunked": chunked}
        if sheet_name:
            params["sheet_name"] = sheet_name
        
        response = requests.post(
            f"{API_BASE_URL}/etl/process/{filename}",
            params=params,
            timeout=300
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error processing file: {str(e)}")
        return {}


def process_excel_with_context(filename: str, context_key: Optional[str] = None) -> Dict[str, Any]:
    """Process Excel and store in MCP context."""
    try:
        params = {}
        if context_key:
            params["context_key"] = context_key
        
        response = requests.post(
            f"{API_BASE_URL}/mcp/process-excel/{filename}",
            params=params,
            timeout=300
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error processing with context: {str(e)}")
        return {}


def list_contexts() -> List[str]:
    """List all MCP contexts."""
    try:
        response = requests.get(f"{API_BASE_URL}/mcp/context", timeout=10)
        response.raise_for_status()
        return response.json().get("keys", [])
    except Exception as e:
        st.error(f"Error listing contexts: {str(e)}")
        return []


def get_context(key: str) -> Dict[str, Any]:
    """Get context from MCP server."""
    try:
        response = requests.get(f"{API_BASE_URL}/mcp/context/{key}", timeout=10)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error getting context: {str(e)}")
        return {}


def query_with_context(query: str, context_keys: List[str], model: Optional[str] = None) -> Dict[str, Any]:
    """Query Ollama with context."""
    try:
        params = {"context_keys": context_keys}
        if model:
            params["model"] = model
        
        response = requests.post(
            f"{API_BASE_URL}/mcp/query",
            json={"query": query, **params},
            timeout=120
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        st.error(f"Error querying with context: {str(e)}")
        return {}


# Sidebar Navigation
st.sidebar.title("🤖 Simple Chat Bot")
st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "Navigation",
    ["🏠 Dashboard", "💬 Ollama Chat", "📝 Text Generation", "📊 Excel ETL", "🧠 MCP Context", "🔍 Query with Context"]
)

# Health status in sidebar
st.sidebar.markdown("---")
st.sidebar.subheader("System Status")
health_status = check_api_health()
if health_status["status"] == "healthy":
    st.sidebar.markdown('<p class="status-healthy">✓ API: Healthy</p>', unsafe_allow_html=True)
else:
    st.sidebar.markdown('<p class="status-unhealthy">✗ API: Unavailable</p>', unsafe_allow_html=True)

ollama_status = check_ollama_health()
if ollama_status["status"] == "connected":
    st.sidebar.markdown('<p class="status-healthy">✓ Ollama: Connected</p>', unsafe_allow_html=True)
else:
    st.sidebar.markdown('<p class="status-unhealthy">✗ Ollama: Disconnected</p>', unsafe_allow_html=True)

# Main Content
if page == "🏠 Dashboard":
    st.markdown('<h1 class="main-header">Dashboard</h1>', unsafe_allow_html=True)
    
    # Health checks
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("API Status", health_status.get("status", "unknown").upper())
    
    with col2:
        st.metric("Ollama Status", ollama_status.get("status", "unknown").upper())
    
    with col3:
        contexts = list_contexts()
        st.metric("Active Contexts", len(contexts))
    
    st.markdown("---")
    
    # API Information
    st.subheader("API Information")
    if health_status["status"] == "healthy":
        st.json(health_status.get("data", {}))
    
    # Ollama Information
    st.subheader("Ollama Information")
    if ollama_status["status"] == "connected":
        st.json(ollama_status.get("data", {}))
        
        st.subheader("Available Models")
        models = get_ollama_models()
        if models:
            model_df = pd.DataFrame(models)
            st.dataframe(model_df, use_container_width=True)
        else:
            st.info("No models available. Make sure Ollama is running and you have pulled at least one model.")
    
    # Active Contexts
    st.subheader("Active MCP Contexts")
    if contexts:
        for ctx_key in contexts:
            with st.expander(f"Context: {ctx_key}"):
                ctx_data = get_context(ctx_key)
                st.json(ctx_data)
    else:
        st.info("No active contexts. Process an Excel file or create a context to get started.")

elif page == "💬 Ollama Chat":
    st.markdown('<h1 class="main-header">Ollama Chat</h1>', unsafe_allow_html=True)
    
    # Model selection
    models = get_ollama_models()
    model_names = [m.get("name", "") for m in models] if models else []
    
    if not model_names:
        st.warning("No models available. Please ensure Ollama is running and you have pulled at least one model.")
        st.stop()
    
    selected_model = st.selectbox("Select Model", model_names)
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    
    st.markdown("---")
    
    # Initialize chat history
    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []
    
    # Display chat history
    st.subheader("Chat History")
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.chat_messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            if role == "user":
                st.markdown(f"**You:** {content}")
            else:
                st.markdown(f"**Assistant:** {content}")
            st.markdown("---")
    
    # Chat input
    user_input = st.text_input("Your message:", key="chat_input")
    col1, col2 = st.columns([1, 5])
    
    with col1:
        send_button = st.button("Send", type="primary")
    
    with col2:
        clear_button = st.button("Clear Chat")
    
    if clear_button:
        st.session_state.chat_messages = []
        st.rerun()
    
    if send_button and user_input:
        # Add user message
        st.session_state.chat_messages.append({"role": "user", "content": user_input})
        
        # Get response
        with st.spinner("Thinking..."):
            response = chat_with_ollama(st.session_state.chat_messages, selected_model, temperature)
        
        if response:
            assistant_message = response.get("message", {}).get("content", "No response generated")
            st.session_state.chat_messages.append({"role": "assistant", "content": assistant_message})
            st.rerun()

elif page == "📝 Text Generation":
    st.markdown('<h1 class="main-header">Text Generation</h1>', unsafe_allow_html=True)
    
    # Model selection
    models = get_ollama_models()
    model_names = [m.get("name", "") for m in models] if models else []
    
    if not model_names:
        st.warning("No models available. Please ensure Ollama is running.")
        st.stop()
    
    selected_model = st.selectbox("Select Model", model_names)
    
    col1, col2 = st.columns(2)
    with col1:
        temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    with col2:
        system_prompt = st.text_area("System Prompt (Optional)", height=100)
    
    prompt = st.text_area("Enter your prompt:", height=150)
    
    if st.button("Generate", type="primary"):
        if prompt:
            with st.spinner("Generating..."):
                response = generate_text(prompt, selected_model, system_prompt if system_prompt else None, temperature)
            
            if response:
                st.subheader("Generated Text")
                generated_text = response.get("response", "No response generated")
                st.write(generated_text)
                
                with st.expander("Full Response"):
                    st.json(response)

elif page == "📊 Excel ETL":
    st.markdown('<h1 class="main-header">Excel ETL Pipeline</h1>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Upload", "Process", "View Metadata"])
    
    with tab1:
        st.subheader("Upload Excel File")
        uploaded_file = st.file_uploader(
            "Choose an Excel file",
            type=["xlsx", "xls"],
            help="Upload an Excel file (.xlsx or .xls) for processing"
        )
        
        if uploaded_file is not None:
            if st.button("Upload File", type="primary"):
                with st.spinner("Uploading..."):
                    result = upload_excel_file(uploaded_file)
                
                if result:
                    st.success(f"File uploaded successfully: {result.get('filename', 'Unknown')}")
                    st.json(result)
                    st.session_state.uploaded_filename = result.get("filename")
    
    with tab2:
        st.subheader("Process Excel File")
        
        # Get uploaded filename
        filename = st.text_input("Filename to process:", value=st.session_state.get("uploaded_filename", ""))
        
        col1, col2 = st.columns(2)
        with col1:
            sheet_name = st.text_input("Sheet Name (Optional)", help="Leave empty to process all sheets")
        with col2:
            chunked = st.checkbox("Use Chunked Processing", value=True, help="Recommended for large files")
        
        if st.button("Process File", type="primary") and filename:
            with st.spinner("Processing file (this may take a while for large files)..."):
                result = process_excel_file(
                    filename,
                    sheet_name if sheet_name else None,
                    chunked
                )
            
            if result:
                st.success("File processed successfully!")
                
                # Display results
                for sheet_name_key, sheet_data in result.get("sheets", {}).items():
                    with st.expander(f"Sheet: {sheet_name_key} ({sheet_data.get('rows', 0)} rows)"):
                        st.write(f"**Columns:** {', '.join(sheet_data.get('columns', []))}")
                        
                        # Display sample data
                        if sheet_data.get("data"):
                            df = pd.DataFrame(sheet_data["data"][:100])  # Show first 100 rows
                            st.dataframe(df, use_container_width=True)
                            
                            if len(sheet_data["data"]) > 100:
                                st.info(f"Showing first 100 of {len(sheet_data['data'])} rows")
    
    with tab3:
        st.subheader("File Metadata")
        metadata_filename = st.text_input("Filename:", value=st.session_state.get("uploaded_filename", ""))
        
        if st.button("Get Metadata") and metadata_filename:
            with st.spinner("Fetching metadata..."):
                metadata = get_file_metadata(metadata_filename)
            
            if metadata:
                st.json(metadata)
                
                # Display sheet information
                if metadata.get("sheets_info"):
                    for sheet_name, sheet_info in metadata["sheets_info"].items():
                        with st.expander(f"Sheet: {sheet_name}"):
                            st.write(f"**Columns:** {', '.join(sheet_info.get('columns', []))}")
                            st.write("**Data Types:**")
                            st.json(sheet_info.get("dtypes", {}))

elif page == "🧠 MCP Context":
    st.markdown('<h1 class="main-header">MCP Context Management</h1>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["List Contexts", "View Context", "Process Excel to Context"])
    
    with tab1:
        st.subheader("All Contexts")
        if st.button("Refresh", type="primary"):
            st.rerun()
        
        contexts = list_contexts()
        if contexts:
            st.write(f"**Total Contexts:** {len(contexts)}")
            for ctx_key in contexts:
                with st.expander(f"Context: {ctx_key}"):
                    ctx_data = get_context(ctx_key)
                    if ctx_data:
                        st.json(ctx_data)
        else:
            st.info("No contexts available. Process an Excel file to create a context.")
    
    with tab2:
        st.subheader("View Specific Context")
        context_key = st.text_input("Context Key:")
        
        if st.button("Load Context") and context_key:
            ctx_data = get_context(context_key)
            if ctx_data:
                st.json(ctx_data)
            else:
                st.error("Context not found")
    
    with tab3:
        st.subheader("Process Excel and Store in Context")
        excel_filename = st.text_input("Excel Filename:", value=st.session_state.get("uploaded_filename", ""))
        context_key = st.text_input("Context Key (Optional):", help="Leave empty for auto-generated key")
        
        if st.button("Process and Store", type="primary") and excel_filename:
            with st.spinner("Processing and storing in context..."):
                result = process_excel_with_context(excel_filename, context_key if context_key else None)
            
            if result:
                st.success(f"Processed and stored in context: {result.get('context_key', 'Unknown')}")
                st.json(result)

elif page == "🔍 Query with Context":
    st.markdown('<h1 class="main-header">Query with Context</h1>', unsafe_allow_html=True)
    
    # Get available contexts
    contexts = list_contexts()
    
    if not contexts:
        st.warning("No contexts available. Please process an Excel file first to create a context.")
        st.stop()
    
    # Model selection
    models = get_ollama_models()
    model_names = [m.get("name", "") for m in models] if models else []
    
    if not model_names:
        st.warning("No models available. Please ensure Ollama is running.")
        st.stop()
    
    selected_model = st.selectbox("Select Model", model_names)
    
    # Context selection
    selected_contexts = st.multiselect(
        "Select Contexts to Use",
        contexts,
        default=contexts[:1] if contexts else []
    )
    
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    
    st.markdown("---")
    
    # Query input
    query = st.text_area("Enter your query:", height=150, help="Ask questions about the data in your contexts")
    
    if st.button("Query", type="primary") and query and selected_contexts:
        with st.spinner("Querying with context..."):
            result = query_with_context(query, selected_contexts, selected_model)
        
        if result:
            st.subheader("Response")
            response_data = result.get("response", {})
            response_text = response_data.get("message", {}).get("content", "No response")
            st.write(response_text)
            
            with st.expander("Full Response"):
                st.json(result)
            
            with st.expander("Query Details"):
                st.write(f"**Query:** {result.get('query', '')}")
                st.write(f"**Context Keys Used:** {', '.join(result.get('context_keys', []))}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>Simple Chat Bot API - Enterprise Backend with Ollama, MCP, and ETL</div>",
    unsafe_allow_html=True
)


