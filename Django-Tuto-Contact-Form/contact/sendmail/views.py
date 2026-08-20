from django.shortcuts import render, redirect
from django.urls import reverse
from django.http import HttpRequest
from django.core.mail import send_mail

# Create your views here.
def contact_view(request):
    if request.method== 'POST':
        name = request.POST.get("name")
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        website = request.POST.get('website')
        message = request.POST.get('message')

        subject = f"Message de {name}"
        body = f"""
            Nom : {name}
            Email : {email}
            Téléphone : {phone}
            Siteweb : {website}
            Message : {message}
        """
        send_mail(subject, body, email, ['justech.agency@gmail.com'])
        return redirect(reverse('confirmation') + f'?name={name}&email={email}')

    return render(request, 'index.html')

def confirmation_view(request: HttpRequest):
    name = request.GET.get('name')
    email = request.GET.get('email')

    context = {'name':name, 'email':email}
    return render(request, 'confirmation.html', context)