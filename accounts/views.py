from django.shortcuts import render
from django.http import HttpResponse


def user_dashboard(request):
    if request.user.is_authenticated:
        username = request.user.username
        return render(request, 'accounts/dashboard.html', {
            'username': username
        })
    else:
        return HttpResponse("Access Denied")


def user_settings(request):
    if request.method == "POST":
        theme = request.POST.get('theme')
        language = request.POST.get('language')

        return HttpResponse(
            f"Settings updated successfully! Theme: {theme}, Language: {language}"
        )

    return render(request, 'accounts/settings.html')
