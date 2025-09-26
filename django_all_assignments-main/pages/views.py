from django.shortcuts import render


def home(request):
    context = {
        'title': 'home',
        'features': [
            'Nicole Jeremiah Acuin', 'BSIT-3B', 'acuinnicole21@gmail.com'
        ],
    }
    return render(request, 'home.html', context)


def announcement(request):
    context = {
        'title': 'announcement',
        'featured': [
            'Assignment 3', 'No  Due Date', 'Jessie Paragas',
        ],
    }
    return render(request, 'announcement.html', context)

def gallery(request):
    images = [
        'Nj.jpg', 'Nics.jpg',
    ]
    return render(request, 'gallery.html', {'images': images})
