from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from openai import OpenAI
import os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/generate-recipe", response_class=HTMLResponse)
async def generate_recipe(
    request: Request,
    api_key: str = Form(...),
    dietary_preference: str = Form(...)
):
    try:
        # Initialize OpenAI client with user's API key
        client = OpenAI(api_key=api_key)
        
        # Create prompt based on dietary preference
        preference_text = {
            "vegetarian": "vegetarian (no meat but dairy and eggs are okay)",
            "vegan": "vegan (no animal products)",
            "no_restrictions": "with no dietary restrictions"
        }
        
        prompt = f"Generate a Thanksgiving recipe that is {preference_text[dietary_preference]}. Provide the recipe in exactly one paragraph that includes the dish name, main ingredients, and cooking instructions. Keep it concise and practical."
        
        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful chef assistant that provides concise Thanksgiving recipes."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        
        recipe = response.choices[0].message.content
        
        return templates.TemplateResponse("index.html", {
            "request": request,
            "recipe": recipe,
            "dietary_preference": dietary_preference
        })
        
    except Exception as e:
        error_message = f"Error: {str(e)}"
        return templates.TemplateResponse("index.html", {
            "request": request,
            "error": error_message
        })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

