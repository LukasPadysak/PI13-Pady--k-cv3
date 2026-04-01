from django.shortcuts import render,redirect
from .models import Kruzok,Veduci

def zoznam_kruzkov(request):
    dni_poradie = {
        "pondelok": 1,
        "utorok": 2,
        "streda": 3,
        "stvrtok": 4,
        "piatok": 5,
    }

    kruzky = Kruzok.objects.all()

   
    kruzky = sorted(
        kruzky,
        key=lambda k: dni_poradie.get(str(k.den).strip().lower(), 999)
    )

    return render(request, 'kruzky/zoznam_kruzkov.html', {'kruzky': kruzky})



def pridat_kruzok(request):
    if request.method == 'POST':
        meno_veduceho = request.POST['meno_veduceho']
        email_veduceho = request.POST['email_veduceho']
        nazov = request.POST['nazov']
        den = request.POST['den']
        miestnost = request.POST['miestnost']

        veduci, created = Veduci.objects.get_or_create(
            email=email_veduceho,
            defaults={'meno': meno_veduceho}
        )

        Kruzok.objects.create(
            nazov=nazov,
            den=den,
            miestnost=miestnost,
            veduci=veduci
        )

        return redirect('zoznam_kruzkov')

    return render(request, 'kruzky/pridat_kruzok.html')