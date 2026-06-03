import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "agrotwin.settings")
django.setup()

from django.template.loader import get_template
from django.template import TemplateDoesNotExist, TemplateSyntaxError

templates = []
for root, dirs, files in os.walk('templates'):
    for file in files:
        if file.endswith('.html'):
            rel_path = os.path.relpath(os.path.join(root, file), 'templates')
            templates.append(rel_path.replace('\\', '/'))

for t in templates:
    try:
        get_template(t)
    except TemplateDoesNotExist:
        print(f"Missing: {t}")
    except TemplateSyntaxError as e:
        print(f"SyntaxError in {t}: {e}")
    except Exception as e:
        print(f"Error in {t}: {e}")
