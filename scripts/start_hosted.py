"""Initialize a dedicated synthetic database; never reset existing records."""
import os
import sys
from pathlib import Path
root = Path(__file__).resolve().parent.parent
os.chdir(root)
sys.path.insert(0, str(root))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'careflow.settings_hosted')
import django
django.setup()
from django.core.management import call_command
call_command('migrate', interactive=False)
from django.test.utils import override_settings
with override_settings(DEBUG=True):
    call_command('seed_synthetic')

os.execvp('gunicorn', ['gunicorn', 'careflow.wsgi_hosted:application', '--bind', '0.0.0.0:' + os.getenv('PORT', '10000'), '--workers', '1', '--threads', '2', '--timeout', '90', '--access-logfile', '-'])
