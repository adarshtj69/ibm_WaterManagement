# SDG 6 AI Assistant - Water & Sanitation Chatbot

A professional AI chatbot that provides expert guidance on water conservation and sanitation practices, built with Flask and Google's Generative AI.

## 🌟 Features

- **Expert Water Conservation Advice** - Get actionable tips for saving water
- **Sanitation Best Practices** - Learn proper hygiene and sanitation methods
- **Structured Responses** - Clean, organized output with key points and quick actions
- **Professional UI** - Modern, responsive web interface
- **Automatic Classification** - Routes questions to appropriate experts

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd Chatbot_IBM
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables
Create a `.env` file in the project root:
```bash
cp env_file.txt .env
```

Edit the `.env` file with your API keys:
```env
# API Keys
GOOGLE_API_KEY=your_google_api_key_here

# Flask Configuration
FLASK_ENV=development
FLASK_DEBUG=True
FLASK_PORT=5003
```

### 4. Run the Application
```bash
python3 app.py
```

### 5. Access the Chatbot
Open your browser and go to: `http://127.0.0.1:5003`

## 📋 Prerequisites

- Python 3.8+
- Google Generative AI API key
- pip (Python package installer)

## 🔧 Configuration

### Environment Variables
- `GOOGLE_API_KEY` - Your Google Generative AI API key
- `FLASK_PORT` - Port for the Flask server (default: 5003)
- `FLASK_DEBUG` - Enable debug mode (default: True)

### API Key Setup
1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Create a new API key
3. Add it to your `.env` file

## 🎯 Usage

### Web Interface
1. Open `http://127.0.0.1:5003` in your browser
2. Ask questions about water conservation or sanitation
3. Get structured, actionable advice

### Example Questions
- "How can I save water?"
- "What are good sanitation practices?"
- "How can I improve water conservation at home?"

### Response Format
The chatbot provides structured responses with:
- **Key Points** - Most important actionable tips
- **Quick Actions** - Immediate steps you can take
- **Impact** - Why these actions matter

## 🛠️ Development

### Project Structure
```
Chatbot_IBM/
├── app.py              # Flask application
├── chatbot.py          # LangGraph chatbot logic
├── templates/
│   └── index.html      # Web interface
├── .env                # Environment variables (create this)
├── .gitignore          # Git ignore file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

### Running in Development
```bash
# Run with auto-reload
python3 app.py

# Run on different port
FLASK_PORT=5004 python3 app.py
```

## 🔒 Security

- API keys are stored in `.env` file (not committed to git)
- `.gitignore` excludes sensitive files
- Environment variables are used for configuration

## 📦 Dependencies

- **Flask** - Web framework
- **python-dotenv** - Environment variable management
- **google-generativeai** - Google's Generative AI API
- **langgraph** - Graph-based AI workflows
- **langchain-core** - Core LangChain functionality

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License.

## 🆘 Troubleshooting

### Common Issues

**Port already in use:**
```bash
# Check what's using the port
lsof -i :5003

# Kill the process
kill -9 [PID]

# Or use a different port
FLASK_PORT=5004 python3 app.py
```

**API Key Error:**
- Ensure your `.env` file exists and contains `GOOGLE_API_KEY`
- Verify your API key is valid and has proper permissions

**Module not found:**
```bash
pip install -r requirements.txt
```

## 📞 Support

For issues or questions, please open an issue in the repository. 