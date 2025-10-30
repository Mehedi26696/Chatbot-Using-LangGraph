# 🤖 Advanced LangGraph Chatbot with Tools Integration

![Chatbot UI](chatbotUI.png)

A sophisticated AI chatbot built with **LangChain**, **LangGraph**, **Google Gemini**, and **Streamlit**, featuring advanced conversation management, tool integration, and persistent chat history.

<!-- 🔰 Tech Stack Badges -->
[![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit&logoColor=white)]()
[![LangChain](https://img.shields.io/badge/LangChain-Integration-2D6CC0?logo=chainlink&logoColor=white)]()
[![LangGraph](https://img.shields.io/badge/LangGraph-Orchestration-7C4DFF?logo=graph&logoColor=white)]()
[![Gemini](https://img.shields.io/badge/AI-Google%20Gemini-4285F4?logo=google&logoColor=white)]()
[![LangSmith](https://img.shields.io/badge/Monitoring-LangSmith-00BFA6?logo=chartbar&logoColor=white)]()
[![SQLite](https://img.shields.io/badge/Database-SQLite-07405E?logo=sqlite&logoColor=white)]()
[![AlphaVantage](https://img.shields.io/badge/Stocks-Alpha%20Vantage-F59E0B?logo=chartdotjs&logoColor=white)]()
[![WeatherStack](https://img.shields.io/badge/Weather-WeatherStack-00B8D9?logo=cloud&logoColor=white)]()
[![DuckDuckGo](https://img.shields.io/badge/Search-DuckDuckGo-FF6600?logo=duckduckgo&logoColor=white)]()


## 🌟 Features

### 🔧 **Tool Integration**

- **🌤️ Weather API**: Real-time weather information
- **📈 Stock Market**: Live stock prices via Alpha Vantage
- **🔍 Web Search**: DuckDuckGo search integration
- **🧮 Calculator**: Mathematical operations

### 💾 **Database Persistence**

- **SQLite Database**: Persistent conversation storage
- **Thread Management**: Multiple conversation threads
- **Chat History**: Resume conversations anytime
- **State Recovery**: Automatic session restoration

### 🔄 **Streaming & Real-time**

- **Real-time Streaming**: Live response generation
- **Tool Status Display**: Visual tool execution feedback
- **Progress Indicators**: Loading states and spinners
- **Dynamic Updates**: Real-time UI updates

### 🧵 **Thread Management**

- **Multi-threaded Conversations**: Separate conversation contexts
- **Thread Switching**: Easy navigation between chats
- **Conversation Previews**: First message preview in sidebar
- **New Chat Creation**: Start fresh conversations instantly

### 📊 **Observability & Monitoring**

- **LangSmith Integration**: Complete conversation tracking
- **Performance Monitoring**: Response time analytics
- **Tool Usage Analytics**: Track tool execution patterns
- **Error Tracking**: Debug conversation flows
- **Usage Insights**: Conversation metrics and statistics

## 🏗️ Architecture

![System Flow](flow.png)

### **Core Components**

1. **LangGraph Backend** (`backend.py`)

   - State management with `ChatState`
   - Tool binding and execution
   - Conditional routing logic
   - SQLite checkpointer integration
2. **Streamlit Frontend** (`frontend.py`)

   - Interactive chat interface
   - Tool execution visualization
   - Thread management sidebar
   - Real-time streaming display
3. **Tool Integration**

   - Weather data fetching
   - Stock price retrieval
   - Web search capabilities
   - Mathematical calculations

## 🛠️ Technical Stack

- **🤖 AI Model**: Google Gemini 2.5 Flash
- **🔗 Framework**: LangGraph for orchestration
- **🖥️ Frontend**: Streamlit for web interface
- **💾 Database**: SQLite with LangGraph checkpointer
- **📊 Observability**: LangSmith for monitoring and analytics
- **🔍Search**: DuckDuckGo Search API
- **🌤️ Weather**: WeatherStack API
- **📊 Stocks**: Alpha Vantage API Stocks 

## 📁 Project Structure

```
Chatbot Using LangGraph/
├── backend.py              # LangGraph backend with tools
├── frontend.py             # Streamlit frontend interface
├── requirements.txt        # Python dependencies
├── .env                    # Environment variables
├── chatbot.db             # SQLite database
├── chatbotUI.png          # UI screenshot
├── flow.png               # Architecture diagram
└── README.md              # This file
```

## 🚀 Quick Start

### 1. **Clone & Setup**

```bash
git clone <repository-url>
cd "Chatbot Using LangGraph"
```

### 2. **Install Dependencies**

```bash
pip install -r requirements.txt
```

### 3. **Environment Setup**

Create a `.env` file with your API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
WEATHER_API_KEY=your_weatherstack_api_key
ALPHAADVANTAGE_API_KEY=your_alphavantage_api_key
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_TRACING_V2=true
LANGSMITH_ENDPOINT="https://api.smith.langchain.com"
LANGCHAIN_PROJECT=your_project_name
```

### 4. **Run the Application**

```bash
streamlit run frontend.py
```

## 🔑 API Keys Required

| Service                 | Purpose           | Get API Key                                   |
| ----------------------- | ----------------- | --------------------------------------------- |
| **Google Gemini** | AI Language Model | [Google AI Studio](https://aistudio.google.com/) |
| **WeatherStack**  | Weather Data      | [WeatherStack](https://weatherstack.com/)        |
| **Alpha Vantage** | Stock Prices      | [Alpha Vantage](https://www.alphavantage.co/)    |
| **LangSmith** | Observability & Monitoring | [LangSmith](https://smith.langchain.com/) |

## 💡 Key Concepts

### 🧵 **Threading System**

```python
# Each conversation has a unique thread ID
CONFIG = {'configurable': {'thread_id': st.session_state.thread_id}}

# Load previous conversations
messages = load_conversation(thread_id)
```

### 💾 **Database Integration**

```python
# SQLite checkpointer for persistence
conn = sqlite3.connect(database="chatbot.db", check_same_thread=False)
checkpointer = SqliteSaver(conn=conn)
```

### 🔄 **Streaming Implementation**

```python
# Real-time response streaming
def ai_only_stream():
    for message_chunk, metadata in chatbot.stream(
        {"messages": [HumanMessage(content=user_input)]},
        config=CONFIG,
        stream_mode="messages",
    ):
        if isinstance(message_chunk, AIMessage):
            yield message_chunk.content
```

### 🛠️ **Tool Definition**
```python
@tool
def get_weather_data(city: str) -> dict:
    """Fetch current weather data for a city."""
    url = f"https://api.weatherstack.com/current?access_key={api_key}&query={city}"
    return requests.get(url).json()
```

### 📊 **LangSmith Observability**
```python
# LangSmith automatically tracks all conversations
# Environment variables enable tracing
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=chatbot_project

# All tool calls, responses, and errors are logged
# Access detailed analytics at https://smith.langchain.com/
```

## 🎯 Usage Examples


### 🛠️ **Tool Definition**

```python
@tool
def get_weather_data(city: str) -> dict:
    """Fetch current weather data for a city."""
    url = f"https://api.weatherstack.com/current?access_key={api_key}&query={city}"
    return requests.get(url).json()
```

## 🎯 Usage Examples

### **Weather Query**

```
User: "What's the weather like in New York?"
🔧 Using `get_weather_data`...
✅ Used tool: `get_weather_data`
Assistant: The current weather in New York is 72°F with clear skies...
```

### **Stock Information**

```
User: "What's the current price of AAPL?"
🔧 Using `get_stock_price`...
✅ Used tool: `get_stock_price`
Assistant: Apple Inc. (AAPL) is currently trading at $150.25...
```

### **Web Search**

```
User: "Search for latest AI news"
🔧 Using `duckduckgo_search`...
✅ Used tool: `duckduckgo_search`
Assistant: Here are the latest AI news articles I found...
```

### **Mathematical Operations**

```
User: "Calculate 157 * 89"
🔧 Using `calculator`...
✅ Used tool: `calculator`
Assistant: 157 × 89 = 13,973
```

## 🔄 Conversation Flow

![LangSmith Monitoring](langsmith.png)

1. **User Input** → Streamlit interface
2. **Message Processing** → LangGraph routing
3. **Tool Decision** → Conditional logic
4. **Tool Execution** → External API calls
5. **Response Generation** → Gemini AI
6. **Stream Display** → Real-time UI update
7. **Database Storage** → SQLite persistence

## 🎨 UI Features

### **Main Interface**

- Clean chat interface with user/assistant messages
- Real-time streaming with typing indicators
- Tool execution status with progress bars
- Responsive design for all screen sizes

### **Sidebar Features**

- **New Chat**: Start fresh conversations
- **Conversation List**: Browse previous chats
- **Thread Previews**: See first message of each chat
- **Thread Switching**: Resume any conversation instantly

### **Tool Visualization**

- **🔧 Active Tool**: Shows which tool is running
- **✅ Completion Status**: Indicates when tools finish
- **Progress Feedback**: Real-time execution updates

## 🔧 Customization

### **Adding New Tools**

```python
@tool
def your_custom_tool(parameter: str) -> dict:
    """Your tool description."""
    # Your implementation
    return {"result": "your_result"}

# Add to tools list
tools = [search_tool, get_stock_price, calculator, get_weather_data, your_custom_tool]
```

### **Modifying UI**

```python
# Customize styling in frontend.py
st.markdown("""
<style>
    .your-custom-class {
        /* Your CSS styling */
    }
</style>
""", unsafe_allow_html=True)
```

## 🐛 Troubleshooting

### **Common Issues**

1. **Database Lock Error**

   ```python
   # Ensure check_same_thread=False
   conn = sqlite3.connect(database="chatbot.db", check_same_thread=False)
   ```
2. **API Key Errors**

   ```bash
   # Check .env file exists and has correct keys
   cat .env
   ```
3. **Tool Not Found**

   ```python
   # Verify tool is in tools list
   tools = [search_tool, get_stock_price, calculator, get_weather_data]
   ```

## 📈 Performance Optimization

- **Database Indexing**: Automatic SQLite optimization
- **Connection Pooling**: Efficient database connections
- **Streaming**: Reduced perceived latency
- **Caching**: Session state management

## 🔒 Security Considerations

- **API Key Management**: Environment variables only
- **Input Validation**: Tool parameter validation
- **Error Handling**: Graceful failure management
- **Rate Limiting**: Implicit through API providers

## 📝 Dependencies

```txt
streamlit>=1.28.0
langgraph>=0.0.40
langchain-google-genai>=1.0.0
langchain-community>=0.0.20
langchain-core>=0.1.0
python-dotenv>=1.0.0
requests>=2.31.0
duckduckgo-search>=3.9.0
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📞 Support

For questions and support:

- Create an issue in the repository
- Check the troubleshooting section
- Review the LangGraph documentation

---

**Built with ❤️ using LangChain, LangGraph, Streamlit, and Google Gemini**
