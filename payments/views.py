import stripe
from django.conf import settings
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages

stripe.api_key = settings.STRIPE_SECRET_KEY

def create_checkout(request, amount, court_id):

    checkout_session = stripe.checkout.Session.create(
        payment_method_types=["card"],
        line_items=[{
            "price_data": {
                "currency": "inr",
                "product_data": {
                    "name": f"Court Booking {court_id}",
                },
                "unit_amount": int(amount * 100),
            },
            "quantity": 1,
        }],
        mode="payment",
        success_url="http://127.0.0.1:8000/payments/success/",
        cancel_url="http://127.0.0.1:8000/payments/cancel/",
    )

    return redirect(checkout_session.url)


def payment_success(request):
    from normal_signup_page.models import Court, BookedSlot
    from datetime import date

    court_id = request.session.pop('booking_court_id', None)
    slots = request.session.pop('booking_slots', [])
    booking_date_str = request.session.pop('booking_date', None)
    booking_date = date.fromisoformat(booking_date_str) if booking_date_str else date.today()

    if court_id and slots:
        court = get_object_or_404(Court, id=court_id)
        for slot in slots:
            BookedSlot.objects.get_or_create(court=court, date=booking_date, slot=slot)
        messages.success(request, f'Court {court.court_number} booked successfully for {len(slots)} slot(s).')
    else:
        messages.success(request, "Payment successful! Court booked.")

    return redirect("courts_list")


def payment_cancel(request):
    messages.error(request, "Payment cancelled.")
    return redirect("courts_list")