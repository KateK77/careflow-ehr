from copy import deepcopy
from django.conf import settings
from django.contrib.auth import get_user_model
from django.contrib.auth.models import Group
from django.test import Client, TestCase, override_settings

class PublicDemoTests(TestCase):
    def test_hosted_shortcut_uses_normal_csrf_login_and_filters_accounts(self):
        templates = deepcopy(settings.TEMPLATES)
        templates[0]['DIRS'] = [settings.BASE_DIR / 'templates' / 'hosted']
        templates[0]['OPTIONS']['context_processors'].append('careflow.core.public_demo.context')
        user = get_user_model().objects.create_user(username='physician.demo', email='physician@example.invalid', first_name='Synthetic', last_name='Physician', password='Public-demo-test-2026!')
        user.groups.add(Group.objects.get_or_create(name='Physician')[0])
        get_user_model().objects.create_user(username='administrator.demo', email='private@example.com', password='private-test')
        client = Client(enforce_csrf_checks=True)
        with override_settings(TEMPLATES=templates, PUBLIC_DEMO_LOGIN_PASSWORD='Public-demo-test-2026!'):
            response = client.get('/')
            self.assertContains(response, 'physician.demo')
            self.assertNotContains(response, 'administrator.demo')
            credentials = {'username': user.username, 'password': 'Public-demo-test-2026!'}
            self.assertEqual(client.post('/login/', credentials).status_code, 403)
            response = client.post('/login/', {**credentials, 'csrfmiddlewaretoken': client.cookies['csrftoken'].value})
            self.assertEqual(response.status_code, 302)
            self.assertEqual(int(client.session['_auth_user_id']), user.pk)
            response = client.get('/login/')
            self.assertContains(response, 'physician.demo')
            self.assertNotContains(response, 'administrator.demo')
            self.assertContains(response, 'Sign in with username and password')
