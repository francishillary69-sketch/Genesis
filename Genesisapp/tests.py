from django.test import TestCase
from django.urls import reverse

from Genesisapp.models import Contact


class DeleteContactTests(TestCase):
    def test_delete_contact_removes_record_and_redirects(self):
        contact = Contact.objects.create(
            name='Jane',
            email='jane@example.com',
            subjects='Hello',
            message='Delete me'
        )

        response = self.client.get(reverse('delete', args=[contact.id]))

        self.assertEqual(response.status_code, 302)
        self.assertFalse(Contact.objects.filter(id=contact.id).exists())
