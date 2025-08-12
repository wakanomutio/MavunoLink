from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required

# Replace with your actual Product model once defined
# from .models import Product

# Marketplace homepage - product listing
@login_required
def market_home(request):
    # Example data (replace with real Product.objects.all())
    products = [
        {"id": 1, "name": "Organic Maize", "price": 120, "description": "Fresh farm maize"},
        {"id": 2, "name": "Beans", "price": 150, "description": "Dry beans - red variety"},
    ]
    
    return render(request, 'marketplace/index.html', {'products': products})


# Product detail view
@login_required
def product_detail(request, product_id):
    # Normally you'd fetch the real product like:
    # product = get_object_or_404(Product, id=product_id)

    # Example static data
    product = {
        "id": product_id,
        "name": f"Sample Product {product_id}",
        "price": 100 + int(product_id),
        "description": "This is a detailed description of the product."
    }

    return render(request, 'marketplace/product_detail.html', {'product': product})
