from django.shortcuts import render


def all_jinja(request):
    return render(request , 'all_jinja.html')