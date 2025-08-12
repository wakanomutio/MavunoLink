from django.shortcuts import render

def reviews_list(request):  # Renamed from reviews_view to match urls.py
    return render(request, 'reviews/reviews.html')



def add_review(request):
    return render(request, 'reviews/add_review.html')

