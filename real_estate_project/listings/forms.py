from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, label="Twoje imię")
    email = forms.EmailField(label="Twój email")
    message = forms.CharField(widget=forms.Textarea, label="Wiadomość")