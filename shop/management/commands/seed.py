from django.core.management.base import BaseCommand

from shop.models import Category, Product

DATA = {
    "Electronics": [
        ("Wireless Earbuds", "Bluetooth 5.3 earbuds with a charging case.", 1299, 50),
        ("Bluetooth Speaker", "Portable waterproof speaker with 12 hours of playtime.", 1599, 35),
        ("Power Bank 20000mAh", "Dual USB fast-charging power bank.", 1199, 60),
        ("Smartwatch", "Fitness tracker with heart rate and sleep monitoring.", 2499, 25),
        ("USB-C Fast Charger", "30W wall charger with a USB-C port.", 599, 80),
    ],
    "Clothing": [
        ("Classic White T-Shirt", "100% cotton crew neck tee.", 349, 120),
        ("Slim Fit Jeans", "Stretch denim jeans in dark blue.", 899, 70),
        ("Hooded Sweatshirt", "Soft fleece hoodie with a front pocket.", 1099, 45),
        ("Running Shorts", "Lightweight quick-dry sports shorts.", 449, 90),
        ("Canvas Sneakers", "Everyday low-top canvas shoes.", 1299, 40),
    ],
    "Home & Kitchen": [
        ("Non-Stick Frying Pan", "28 cm pan with a heat-resistant handle.", 799, 55),
        ("Electric Kettle", "1.7 L stainless steel kettle with auto shut-off.", 699, 48),
        ("Ceramic Dinner Set", "16-piece plate and bowl set.", 1899, 20),
        ("Bamboo Cutting Board", "Large chopping board with a juice groove.", 399, 65),
        ("Rice Cooker", "1.8 L cooker with keep-warm function.", 1599, 30),
    ],
    "Books": [
        ("Python Crash Course", "A hands-on introduction to programming with Python.", 1450, 40),
        ("Clean Code", "A handbook of agile software craftsmanship.", 1650, 28),
        ("Atomic Habits", "Build good habits and break bad ones.", 850, 75),
        ("The Pragmatic Programmer", "Your journey to mastery.", 1750, 22),
        ("Django for Beginners", "Build websites with Python and Django.", 1250, 33),
    ],
    "Sports": [
        ("Yoga Mat", "6 mm non-slip exercise mat.", 599, 85),
        ("Adjustable Dumbbell Set", "Adjustable weights up to 20 kg.", 2299, 18),
        ("Basketball", "Size 7 indoor and outdoor ball.", 899, 50),
        ("Jump Rope", "Speed rope with ball bearings.", 199, 150),
        ("Insulated Water Bottle", "750 ml steel bottle that keeps drinks cold for 24 hours.", 499, 95),
    ],
}


class Command(BaseCommand):
    help = "Add sample categories and products"

    def handle(self, *args, **options):
        count = 0
        for category_name, products in DATA.items():
            category, _ = Category.objects.get_or_create(name=category_name)
            for name, description, price, stock in products:
                Product.objects.update_or_create(
                    name=name,
                    defaults={
                        "description": description,
                        "price": price,
                        "stock": stock,
                        "category": category,
                    },
                )
                count += 1
        self.stdout.write(self.style.SUCCESS(f"Done. {count} products ready."))