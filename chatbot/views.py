from django.shortcuts import render

def assistant(request):
    return render(request, 'chatbot/assistant.html')
