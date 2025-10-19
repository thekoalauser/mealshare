from django.test import TestCase, Client
from users.models import CustomUser

class UserTypeTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.regular_user = CustomUser.objects.create_user(
            username='regular1', password='pass', user_type='regular'
        )
        self.admin_user = CustomUser.objects.create_user(
            username='admin1', password='pass', user_type='admin'
        )

    def test_regular_no_staff_privileges(self):
        self.assertFalse(self.regular_user.is_staff)
        self.assertEqual(self.regular_user.user_type, 'regular')
        self.client.login(username='regular1', password='pass')
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)

    def test_admin_staff_privileges(self):
        self.assertTrue(self.admin_user.is_staff)
        self.assertEqual(self.admin_user.user_type, 'admin')
        self.client.login(username='admin1', password='pass')
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 200)

    def test_promote_to_admin(self):
        self.regular_user.user_type = 'admin'
        self.regular_user.save()
        self.assertTrue(self.regular_user.is_staff)
        self.assertEqual(self.regular_user.user_type, 'admin')