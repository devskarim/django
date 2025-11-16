from django import forms
from django.contrib.auth.models import User

class MovieForm(forms.Form):
	title = forms.CharField(max_length=100, label="Sarlavha")
	year = forms.IntegerField(label="Yil")
	genre = forms.CharField(max_length=100, label="Janr")
	during = forms.CharField(max_length=300, label="Davomiyligi")
	desc = forms.CharField(widget=forms.Textarea, label="Tavsif")
	poster = forms.FileField(required=False, label="Poster (rasm) — ixtiyoriy")
	rejisor = forms.CharField(max_length=300, label="Rejissor")
	actor = forms.CharField(widget=forms.Textarea, label="Aktyorlar")

	def clean(self):
		cleaned_data = super().clean()
		title = cleaned_data.get('title')
		year = cleaned_data.get('year')
		actor = cleaned_data.get('actor')

		if title and not title.istitle():
			raise forms.ValidationError("Kino nomi bosh harf bilan bolishi kerak!")

		if year and year < 1080:
			raise forms.ValidationError("Kinoni yili raqam bolishi kerak! ")

		# if actor:
		#     if not all(part.isalpha() for part in actor.replace("","," ).split()):
		#         raise forms.ValidationError("Actorlar faqat matn bolishi kerak.")

		return cleaned_data
	

class UserForm(forms.ModelForm): 
	class Meta: 
		model = User 
		fields = ['username', 'password', 'email']