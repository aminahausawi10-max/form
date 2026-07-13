from django import forms
from .models import Teacher

class Teacher_form(forms.ModelForm):
        class Meta:
            model = Teacher
            fields = '__all__'

        def cleaned_sub(self):
            subject = self.cleaned_data.get("subject")
            
            if len(subject) <3:
                raise forms.ValidationErrors("subject length must be more than 3 length")
            
            return subject
