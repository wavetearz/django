from random import randint
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


def contact_view(request):
    return render(request, 'contact.html')


def sequences_view(request):
    sequences = [
        {"name": "seq_1", "sequence": "ATGCGTAC",},
        {"name": "seq_2", "sequence": "GGCCGGCC"},
        {"name": "seq_3", "sequence": "ATATATAT"},
        {"name": "seq_4", "sequence": "ACGTACGTACGT"},
    ]

    for seq in sequences:
        seq['length'] = len(seq['sequence'])
        seq['gc_content'] = (seq['sequence'].count('G') + seq['sequence'].count('C')) / seq['length'] * 100

    context = {
        'sequences': sequences,
    }
    return render(request, 'sequences.html', context)


def about_view(request):
    mytech = [
        {
            'name': 'HTML',
            'url': 'https://www.w3schools.com/html/',
            'level': 'intermediate'
        },
        {
            'name': 'CSS',
            'url': 'https://www.w3schools.com/css/',
            'level': 'intermediate'
        },
        {
            'name': 'Bootstrap',
            'url': 'https://getbootstrap.com',
            'level': 'beginner'
        },
        {
            'name': 'Python',
            'url': 'https://www.python.org',
            'level': 'intermediate'
        },
        {
            'name': 'Django',
            'url': 'https://www.djangoproject.com',
            'level': 'beginner'
        },
    ]
    context = {
        'lucky_number': randint(1, 10),
        'unlucky_number': randint(1, 10),
        'mytech': mytech,
    }
    return render(request, 'about.html', context)