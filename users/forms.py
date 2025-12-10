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
            "allowed_image_viewers",
        ]
        widgets = {
            "bio": forms.Textarea(attrs={"rows": 3}),
            "sustainability_interests": forms.Textarea(attrs={"rows": 3}),
            "profile_image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
            "allowed_image_viewers": forms.CheckboxSelectMultiple(),
        }
        labels = {
            "nickname": "Nickname / Handle",
            "bio": "Short bio",
            "sustainability_interests": "Sustainability interests",
            "profile_image": "Profile image",
            "allowed_image_viewers": "Users allowed to view your post images",
        }

    def clean_profile_image(self):
        img = self.cleaned_data.get("profile_image")
        if img and img.size > 5 * 1024 * 1024:
            raise forms.ValidationError("Please upload an image ≤ 5 MB.")
        return img

    def __init__(self, *args, **kwargs):
        user = kwargs.pop("user", None)
        super().__init__(*args, **kwargs)
        if user:
            # Exclude current user from the list
            self.fields["allowed_image_viewers"].queryset = CustomUser.objects.exclude(id=user.id)
            self.fields["allowed_image_viewers"].required = False
            self.fields["allowed_image_viewers"].label_from_instance = lambda obj: obj.display_name