import io
from PIL import Image
from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from .models import Memory, LoveNote


class CelebrationAppTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_landing_page_get(self):
        """Landing page should load with 200 OK and show form."""
        response = self.client.get(reverse('landing'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "A Special Surprise Awaits!")
        self.assertContains(response, "Main Tarun hoon")
        self.assertContains(response, "Main Akuu hoon")

    def test_landing_page_post_and_redirect(self):
        """Submitting name and dob should store them in session and redirect to celebration."""
        response = self.client.post(reverse('landing'), {
            'user_role': 'tarun',
            'name': 'Tarun',
            'dob': '2000-09-30'
        })
        self.assertRedirects(response, reverse('celebration'))
        self.assertEqual(self.client.session.get('bf_name'), 'Tarun')
        self.assertEqual(self.client.session.get('user_role'), 'tarun')

    def test_tarun_cannot_upload_photos(self):
        """Tarun (viewer) cannot upload photos; form submission is blocked."""
        session = self.client.session
        session['user_role'] = 'tarun'
        session['user_name'] = 'Tarun'
        session['bf_name'] = 'Tarun'
        session.save()

        image_file = io.BytesIO()
        Image.new('RGB', (100, 100), color='pink').save(image_file, 'jpeg')
        image_file.seek(0)
        uploaded = SimpleUploadedFile('test.jpg', image_file.read(), content_type='image/jpeg')

        response = self.client.post(reverse('memories'), {
            'title': 'Blocked Photo',
            'caption': 'Tarun should not be able to upload',
            'image': uploaded
        })
        self.assertRedirects(response, reverse('memories'))
        # Memory count should remain 0!
        self.assertEqual(Memory.objects.count(), 0)

    def test_akuu_can_upload_photos(self):
        """Akuu (editor) CAN upload photos."""
        session = self.client.session
        session['user_role'] = 'akuu'
        session['user_name'] = 'Akuu'
        session['bf_name'] = 'Tarun'
        session.save()

        image_file = io.BytesIO()
        Image.new('RGB', (100, 100), color='salmon').save(image_file, 'jpeg')
        image_file.seek(0)
        uploaded = SimpleUploadedFile('our_photo.jpg', image_file.read(), content_type='image/jpeg')

        response = self.client.post(reverse('memories'), {
            'title': 'Best Moment with Tarun',
            'caption': 'Watching the sunset together.',
            'image': uploaded
        })
        self.assertRedirects(response, reverse('memories'))
        self.assertEqual(Memory.objects.count(), 1)
        self.assertEqual(Memory.objects.first().title, 'Best Moment with Tarun')

    def test_tarun_cannot_edit_love_note(self):
        """Tarun cannot edit love letter."""
        session = self.client.session
        session['user_role'] = 'tarun'
        session['user_name'] = 'Tarun'
        session['bf_name'] = 'Tarun'
        session.save()

        response = self.client.post(reverse('love_note'), {
            'title': 'Tarun edited this',
            'message': 'This should be blocked',
            'signature': 'Tarun'
        })
        self.assertRedirects(response, reverse('love_note'))
        note = LoveNote.objects.get(id=1)
        self.assertNotEqual(note.title, 'Tarun edited this')

    def test_akuu_can_edit_love_note(self):
        """Akuu CAN edit love letter."""
        session = self.client.session
        session['user_role'] = 'akuu'
        session['user_name'] = 'Akuu'
        session['bf_name'] = 'Tarun'
        session.save()

        response = self.client.post(reverse('love_note'), {
            'title': 'Happy Birthday Mere Pandit Ji (From Akuu)',
            'message': 'Naya pyara message...',
            'special_reasons': 'Reason 1\nReason 2',
            'signature': 'Tumhari Akuu ❤️'
        })
        self.assertRedirects(response, reverse('love_note'))
        note = LoveNote.objects.get(id=1)
        self.assertEqual(note.title, 'Happy Birthday Mere Pandit Ji (From Akuu)')

    def test_switch_role(self):
        """Switch role endpoint works."""
        session = self.client.session
        session['user_role'] = 'tarun'
        session.save()

        response = self.client.get(reverse('switch_role') + '?role=akuu')
        self.assertRedirects(response, reverse('celebration'))
        self.assertEqual(self.client.session.get('user_role'), 'akuu')
