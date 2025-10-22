from typing import Any
from django.http import Http404, HttpRequest
from django.http.response import HttpResponse as HttpResponse
import pytz
from datetime import datetime, timedelta

from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import View
from django.utils.translation import gettext_lazy as _
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from utils.mixins import IsAuthenticated, IsNotAuthenticated
from utils.validations import code_is_valid



from .models import User, ForgetPasswordModel

from .forms import SignInForm, LoginForm, ForgetPasswordForm





class SignInView(IsAuthenticated, View):
    template_name = 'userauth/sign-in.html'
    form = SignInForm

    
    def get(self, request):
        forms = self.form()
        return render(request, self.template_name, {'forms':forms})
    
    def post(self, request):
        forms = self.form(request.POST)
        if forms.is_valid():
            try:
                username = forms.cleaned_data.get('username')
                email = forms.cleaned_data.get('email')
                first_name = forms.cleaned_data.get('first_name')
                last_name = forms.cleaned_data.get('last_name')
                password = forms.cleaned_data.get('password')
                new_user = User(
                    username = username,
                    email = email,
                    last_name = last_name,
                    first_name=first_name
                )
                new_user.set_password(password)
                new_user.save()
                return redirect('login')
            except IntegrityError:
                forms.add_error('username', _('Username already exists'))
        return render(request, self.template_name, {'forms':forms})


class LoginView(IsAuthenticated, View):
    template_name = 'userauth/login.html'
    form = LoginForm

    def get(self, request):
        forms = self.form()
        return render(request, self.template_name, {'forms':forms})
    
    def post(self, request):
        forms = self.form(request.POST)
        if forms.is_valid():
            username = forms.cleaned_data.get('username')
            password = forms.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('home')
            forms.add_error('username', 'user is not exists')
        return render(request, self.template_name, {'forms':forms})
    

class ForgetPasswordSendEmail(IsAuthenticated, View):
    def get(self, request):
        return render(request, 'userauth/forget-password-email-send.html')

    def post(self, request):
        try:
            email = request.POST['email']
            user = User.objects.get(email=email)
            forget = ForgetPasswordModel(user=user)
            forget.save()
            # send email
            print(forget.code)
            return redirect('login')
        except NameError:
            messages.error(request, 'ایمیل اشتباه وارد شده')
        except Exception as e: 
            messages.error(request, 'چنین کاربری وجود ندارد')
        return render(request, 'userauth/forget-password-email-send.html')


class ForgetPasswordChangePassword(View):
    template_name = 'userauth/forget-password-change-password.html'
    def get(self, request, code):
        forget = get_object_or_404(ForgetPasswordModel, code=code)
        if code_is_valid(forget.created):
            forms = ForgetPasswordForm()
            return render(request, self.template_name, {'forms':forms})
        raise Http404

    def post(self, request, code):
        forget = get_object_or_404(ForgetPasswordModel, code=code)
        forms = ForgetPasswordForm(request.POST)
        if forms.is_valid():
            forget.user.set_password(forms.cleaned_data.get('password'))
            forget.user.save()
            return redirect('login')     
        return render(request, self.template_name, {'forms':forms}) 


class ChangePassword(IsNotAuthenticated, View):
    template_name = 'userauth/forget-password-change-password.html'
    def get(self, request):
        forms = ForgetPasswordForm()
        return render(request, self.template_name, {'forms':forms})

    def post(self, request):
        forms = ForgetPasswordForm(request.POST)
        if forms.is_valid():
            request.user.set_password(forms.cleaned_data.get('password'))
            request.user.save()
            return redirect('login')     
        return render(request, self.template_name, {'forms':forms})


def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        return redirect('login')
    raise Http404
