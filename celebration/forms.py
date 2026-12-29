from django import forms
from .models import Memory, LoveNote


class BirthdayEntryForm(forms.Form):
    ROLE_CHOICES = [
        ('tarun', '🎂 Main Tarun hoon (Birthday Boy ❤️)'),
        ('akuu', '💖 Main Akuu hoon (Adding Memories & Notes 🌸)'),
    ]

    user_role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        initial='tarun',
        label="Aap Kaun Hain?",
        widget=forms.RadioSelect(attrs={'class': 'btn-check'})
    )
    name = forms.CharField(
        max_length=100,
        initial="Tarun",
        label="Naam",
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg romantic-input',
            'placeholder': 'Tarun / Pandit Ji / Akuu...',
            'required': True,
            'autocomplete': 'off'
        })
    )
    dob = forms.DateField(
        label="Date of Birth (Tarun's Birthday)",
        initial="1999-10-15",
        widget=forms.DateInput(attrs={
            'type': 'date',
            'class': 'form-control form-control-lg romantic-input',
            'required': True
        })
    )


class MemoryUploadForm(forms.ModelForm):
    class Meta:
        model = Memory
        fields = ['title', 'caption', 'image', 'date_taken']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control romantic-input',
                'placeholder': 'e.g. Best Moment with Tarun, Our First Date, Beach Sunset'
            }),
            'caption': forms.Textarea(attrs={
                'class': 'form-control romantic-input',
                'rows': 3,
                'placeholder': 'Is photo ke baare me kuch pyari si baat likhiye...'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control romantic-input',
                'accept': 'image/*',
                'id': 'memoryImageInput',
                'required': True
            }),
            'date_taken': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control romantic-input'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['title'].required = False
        self.fields['caption'].required = False
        self.fields['date_taken'].required = False


class LoveNoteForm(forms.ModelForm):
    class Meta:
        model = LoveNote
        fields = ['title', 'message', 'special_reasons', 'signature']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control romantic-input'}),
            'message': forms.Textarea(attrs={'class': 'form-control romantic-input', 'rows': 7}),
            'special_reasons': forms.Textarea(attrs={
                'class': 'form-control romantic-input',
                'rows': 5,
                'placeholder': 'Har line me ek pyari wajah likhiye ki aap unse kitna pyar karti hain...'
            }),
            'signature': forms.TextInput(attrs={'class': 'form-control romantic-input'}),
        }
