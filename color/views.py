from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def favorite_color(request):
    if request.method == "POST":
        name = request.POST['name']
        color = request.POST['color']

        return render(request, 'result.html', {
            'name': name,
            'color': color,
            'data': request.POST
        })

    return render(request, 'form.html')