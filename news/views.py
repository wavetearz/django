from collections import Counter
from datetime import datetime

from django.shortcuts import render
import requests

def lotto_view(request):
    response = requests.get('http://www.mbnet.com.pl/dl.txt')

    data = [entry.split() for entry in response.text.splitlines()]
    latest_draw_date = datetime.strptime(data[-1][1], '%d.%m.%Y').date()
    draws = [
        [int(number) for number in entry[2].split(',')]
        for entry in data
    ]
    frequencies = Counter(number for draw in draws for number in draw)
    total_numbers = sum(len(draw) for draw in draws)

    number_statistics = [
        {
            'number': number,
            'count': frequencies[number],
            'percentage': frequencies[number] / total_numbers * 100,
        }
        for number in range(1, 50)
    ]
    context = {
        'data': data,
        'latest_draw_date': latest_draw_date,
        'total_draws': len(data),
        'number_statistics': number_statistics,
    }
    return render(request, 'news/lotto.html', context)