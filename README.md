# AI Job Agent 🤖

An intelligent AI-powered job search agent built with LangChain and Google Gemini that helps users find job listings and salary information using natural language queries.

## ✨ Features

- 🔍 Natural language job search powered by Google Gemini
- 🌐 Real-time web search using SerpAPI
- 🚀 FastAPI REST API for easy integration
- 🤖 ReAct agent pattern for intelligent reasoning
- 📊 Returns job titles, links, and descriptions

## 🛠️ Tech Stack

- **LangChain** - AI agent framework
- **Google Gemini 2.0** - Large language model
- **FastAPI** - Modern web framework
- **SerpAPI** - Google search API
- **Python 3.13** - Programming language

## 📋 Prerequisites

- Python 3.13 or higher
- Google Gemini API key
- SerpAPI key

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd ai-job-agent
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   
   Create a `.env` file in the project root:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   SERPAPI_API_KEY=your_serpapi_key_here
   ```

   - Get Gemini API key: https://aistudio.google.com/apikey
   - Get SerpAPI key: https://serpapi.com/manage-api-key

## 🎯 Usage

### Start the Server

```bash
uvicorn app:app --reload
```

The API will be available at `http://localhost:8000`

### Make a Query

**Using curl:**
```bash
curl "http://localhost:8000/ask?q=Find%20software%20engineer%20jobs%20in%20San%20Francisco"
```

**Using browser:**
```
http://localhost:8000/ask?q=Find software engineer jobs in San Francisco
```

**Using Python:**
```python
import requests

response = requests.get(
    "http://localhost:8000/ask",
    params={"q": "Find remote Python developer jobs"}
)
print(response.json())
```

## 📡 API Endpoints

### GET `/ask`

Search for jobs using natural language queries.

**Parameters:**
- `q` (string, required): Your job search query

**Example Request:**
```
GET /ask?q=What are the highest paying AI jobs in Silicon Valley?
```

**Example Response:**
```json
{
  "response": "Based on my search, here are the highest paying AI jobs in Silicon Valley:\n\n1. Senior Machine Learning Engineer at Google - $250k-$400k\n..."
}
```

## 📁 Project Structure

```
ai-job-agent/
├── agent.py           # AI agent logic and LangChain configuration
├── app.py            # FastAPI application
├── tools.py          # Custom tools (Google search)
├── requirements.txt  # Python dependencies
├── .env             # Environment variables (not in git)
└── README.md        # This file
```

## 🔧 How It Works

1. User sends a natural language query to the `/ask` endpoint
2. FastAPI routes the request to the agent
3. The agent uses Google Gemini to understand the query
4. Agent decides whether to use the Google Search tool
5. SerpAPI fetches real-time job listings from Google
6. Agent processes results and generates a natural language response
7. Response is returned to the user

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is open source and available under the MIT License.

## ⚠️ Important Notes

- Never commit your `.env` file to version control
- Rotate your API keys if they are accidentally exposed
- SerpAPI free tier has limited requests per month
- Google Gemini API usage may incur costs based on usage

## 🐛 Troubleshooting

**Import errors:**
- Make sure you activate the virtual environment
- Reinstall dependencies: `pip install -r requirements.txt`

**API not working:**
- Check your API keys in `.env` file
- Verify your SerpAPI quota hasn't been exceeded
- Ensure port 8000 is not already in use

## 📞 Support

For issues and questions, please open an issue in the repository.
