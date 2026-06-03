import json
import os
import requests
import google.generativeai as genai
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
from .serializers import *

# Initialize Gemini
genai.configure(api_key=settings.GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

@csrf_exempt
def predict_yield(request):
    """
    POST /api/predict-yield/
    Returns AI predicted yield based on farm factors
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            crop = data.get('crop', 'wheat')
            water = data.get('water_availability', 100)
            fert = data.get('fertilizer_level', 100)
            
            prompt = f"Act as an expert agronomist AI. A farmer is growing {crop}. Their water availability is at {water}% and their fertilizer usage is {fert}% of optimal. Calculate a brief estimated yield output in tons/ha and provide 1 sentence of advice. Return ONLY a JSON with keys 'yield_tha' (float) and 'advice' (string)."
            
            response = model.generate_content(prompt)
            # Safe parse mock (In real prod, parse JSON carefully)
            res_text = response.text.strip().replace("```json", "").replace("```", "")
            return JsonResponse(json.loads(res_text))
            
        except Exception as e:
            # Fallback mock if API fails
            return JsonResponse({'yield_tha': 3.8, 'advice': 'Error processing AI insight. Default fallback active.'})
            
    return JsonResponse({'error': 'POST required'}, status=405)

@csrf_exempt
def recommend_irrigation(request):
    """
    POST /api/recommend-irrigation/
    """
    return JsonResponse({'status': 'ok', 'recommendation': 'Trigger 15mm irrigation cycle focusing on Plot B.'})

@csrf_exempt
def run_simulation(request):
    """
    POST /api/run-simulation/
    """
    return JsonResponse({'status': 'ok', 'message': 'Simulation processing complete.'})

@csrf_exempt
def climate_advisory(request):
    return JsonResponse({'status': 'ok', 'advisory': 'Warning: high winds expected.'})

@csrf_exempt
def get_weather(request):
    city = request.GET.get('city', 'Coimbatore')
    api_key = getattr(settings, 'OPENWEATHER_API_KEY', '')
    
    if api_key and api_key != 'your_openweather_api_key_here':
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                data = response.json()
                return JsonResponse({
                    'temp': round(data['main']['temp']),
                    'humidity': data['main']['humidity'],
                    'wind_speed': data['wind']['speed'],
                    'description': data['weather'][0]['description'].title(),
                    'city': data['name'],
                    'country': data['sys'].get('country', ''),
                    'live': True
                })
        except Exception:
            pass  # Fallback to mock on network error
            
    # Mocking OpenWeatherMap fallback due to missing API key or failure
    return JsonResponse({
        'temp': 32,
        'humidity': 65,
        'wind_speed': 12,
        'description': 'Partly Cloudy',
        'city': city,
        'country': 'IN',
        'live': False
    })

@csrf_exempt
def send_alert(request):
    if request.method == 'POST':
        return JsonResponse({'status': 'success', 'message': 'Alert broadcasted to farmer.'})
    return JsonResponse({'error': 'POST required'}, status=405)

@csrf_exempt
def ai_chat(request):
    """
    POST /api/ai-chat/
    Fast AI Chatbot endpoint
    """
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            message = data.get('message', '')
            
            api_key = getattr(settings, 'GOOGLE_API_KEY', '')
            if not api_key or api_key == 'your_google_api_key_here':
                import time
                time.sleep(0.5)
                return JsonResponse({'reply': f"**[Demo Mode]** I see you asked about: '{message}'. To get real AI insights, please configure the `GOOGLE_API_KEY` in your environment. For now, I recommend ensuring your crops have adequate water!"})

            from django.utils import translation
            user_lang = translation.get_language()
            
            prompt = f"Act as an expert agricultural AI assistant named AgroTwin AI. The user's current language is {user_lang}. A farmer asks: '{message}'. Provide a helpful, concise, and professional answer tailored for modern farming in the user's language ({user_lang})."
            
            response = model.generate_content(prompt)
            return JsonResponse({'reply': response.text.strip()})
        except Exception as e:
            print("AI Chat Error:", str(e))
            return JsonResponse({'reply': 'Sorry, my neural link is currently down or the API key is invalid. Please try again later.'})
    return JsonResponse({'error': 'POST required'}, status=405)
