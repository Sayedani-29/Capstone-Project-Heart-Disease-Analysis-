# Contributing to Heart Disease Prediction System

First off, thank you for considering contributing to this project! 🎉

## How Can I Contribute?

### 🐛 Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When you create a bug report, include as many details as possible:

- **Use a clear and descriptive title**
- **Describe the exact steps to reproduce the problem**
- **Provide specific examples**
- **Describe the behavior you observed and what you expected**
- **Include screenshots if applicable**
- **Include your environment details** (OS, Python version, etc.)

### 💡 Suggesting Enhancements

Enhancement suggestions are welcome! Please provide:

- **A clear and descriptive title**
- **A detailed description of the proposed feature**
- **Explain why this enhancement would be useful**
- **List any alternatives you've considered**

### 🔧 Pull Requests

1. **Fork the repository** and create your branch from `main`
   ```bash
   git checkout -b feature/AmazingFeature
   ```

2. **Make your changes**
   - Write clear, commented code
   - Follow the existing code style
   - Update documentation if needed

3. **Test your changes**
   - Ensure the application runs without errors
   - Test all affected functionality

4. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/AmazingFeature
   ```

6. **Open a Pull Request**

## Code Style Guidelines

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add comments for complex logic
- Keep functions small and focused

### Commits
- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters
- Reference issues and pull requests liberally

## Project Structure

```
heart-disease-prediction/
├── streamlit_app_improved.py  # Frontend application
├── main.py                     # Backend API
├── best_heart_disease_model.pkl # ML model
└── requirements.txt            # Dependencies
```

## Development Setup

1. Clone your fork
   ```bash
   git clone https://github.com/Sayedani-29/heart-disease-prediction.git
   ```

2. Create a virtual environment
   ```bash
   python -m venv venv
   source venv/bin/activate  
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application
   ```bash
   # Terminal 1: Start API
   uvicorn main:app --reload
   
   # Terminal 2: Start Streamlit
   streamlit run streamlit_app_improved.py
   ```

## Areas for Contribution

- 🎨 **UI/UX Improvements**: Enhance the user interface
- 📊 **Model Enhancement**: Improve prediction accuracy
- 🧪 **Testing**: Add unit tests and integration tests
- 📝 **Documentation**: Improve or translate documentation
- 🐛 **Bug Fixes**: Fix reported issues
- ✨ **New Features**: Add new functionality

## Questions?

Feel free to open an issue for any questions or concerns!

## Code of Conduct

- Be respectful and inclusive
- Accept constructive criticism gracefully
- Focus on what's best for the community
- Show empathy towards others

Thank you for contributing! 💖
