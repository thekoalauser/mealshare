from django import forms
from .models import CustomUser

class ProfileImageForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ["profile_image"]
        widgets = {
            "profile_image": forms.ClearableFileInput(attrs={"accept": "image/*"})
        }

    def clean_profile_image(self):
        img = self.cleaned_data.get("profile_image")
        if img and img.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Please upload an image ≤ 5 MB.")
        return img
