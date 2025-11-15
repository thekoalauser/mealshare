from django import forms
from .models import CustomUser


class ProfileImageForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            "nickname",
            "bio",
            "sustainability_interests",
            "profile_image",
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3}),
            "sustainability_interests": forms.Textarea(attrs={"rows": 3}),
            "profile_image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        }
        labels = {
            "nickname": "Nickname / Handle",
            "bio": "Short bio",
            "sustainability_interests": "Sustainability interests",
            "profile_image": "Profile image",
        }

    def clean_profile_image(self):
        img = self.cleaned_data.get("profile_image")
        if img and img.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Please upload an image ≤ 5 MB.")
        return img
