from django.shortcuts import render

def verify_input(request):
    return render(request, 'verification/verify_input.html')

def flag_product(request):
    return render(request, 'verification/flag_product.html')
