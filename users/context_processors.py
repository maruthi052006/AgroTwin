from .translations import TRANSLATIONS
from django.utils import translation

def translation_processor(request):
    lang = translation.get_language()
    if '-' in lang:
        lang = lang.split('-')[0] # Get 'en' from 'en-us'
    
    # Fallback to English if language not in our dictionary
    t_dict = TRANSLATIONS.get(lang, TRANSLATIONS['en'])
    
    return {
        't': t_dict,
        'CURRENT_LANGUAGE': lang
    }
