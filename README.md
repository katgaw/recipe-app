# Thanksgiving Recipe Generator

A simple FastAPI application that generates Thanksgiving recipes using GPT-4o based on dietary preferences.

## Features

- 🦃 Generate Thanksgiving recipes with GPT-4o
- 🌱 Support for dietary preferences: Vegan, Vegetarian, or No Restrictions
- 🔒 Secure: User provides their own OpenAI API key (not stored)
- 🎨 Beautiful, modern UI

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the App

Start the FastAPI server:
```bash
python main.py
```

Or use uvicorn directly:
```bash
uvicorn main:app --reload
```

The app will be available at: `http://localhost:8000`

## Usage

1. Open your browser and go to `http://localhost:8000`
2. Enter your OpenAI API key (get one at https://platform.openai.com/api-keys)
3. Select your dietary preference
4. Click "Generate Recipe"
5. Enjoy your AI-generated Thanksgiving recipe!

## Requirements

- Python 3.8+
- OpenAI API key
- Internet connection

## Note

Your API key is only used for the recipe generation request and is not stored anywhere.

