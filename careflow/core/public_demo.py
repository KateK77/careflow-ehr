"""Read-only public shortcuts for the dedicated synthetic hosted database."""
from django.conf import settings
from django.contrib.auth import get_user_model
from careflow.patients.access import READ_ROLES


def context(request):
    accounts = []
    password = getattr(settings, 'PUBLIC_DEMO_LOGIN_PASSWORD', '')
    if password and not request.user.is_authenticated:
        for role in READ_ROLES:
            username = f'{role.lower()}.demo'
            if get_user_model().objects.filter(username=username, email=f'{role.lower()}@example.invalid', first_name='Synthetic', last_name=role, is_active=True, groups__name=role).exists():
                accounts.append({'username': username, 'label': 'Front desk' if role == 'FrontDesk' else role})
    return {'public_demo_accounts': accounts, 'public_demo_password': password if accounts else ''}
