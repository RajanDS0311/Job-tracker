from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


class StyledFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class SignupForm(StyledFormMixin, UserCreationForm):
    pass


class LoginForm(StyledFormMixin, AuthenticationForm):
    pass