from django.test import TestCase


class WelcomeViewTests(TestCase):
    def test_welcome_page_is_available_at_root(self):
        response = self.client.get('/welcome/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome to user accounts!')

    def test_welcome_page_without_trailing_slash_redirects(self):
        response = self.client.get('/welcome')

        self.assertRedirects(response, '/welcome/', status_code=301)

    def test_welcome_page_remains_available_under_accounts(self):
        response = self.client.get('/accounts/welcome/')

        self.assertEqual(response.status_code, 200)
