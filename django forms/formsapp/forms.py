# Copyright (c) 2026 Ankan Ghosh
# All rights reserved.

from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ["name", "email", "message"]
