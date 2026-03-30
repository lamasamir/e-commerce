from django import forms
from .models import Payment

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['payment_method']  # amount, user, order, product set in view
        widgets = {
            'payment_method': forms.Select(
                choices=[
                    ('COD', 'Cash on Delivery'),
                    ('Khalti', 'Khalti'),
                    ('eSewa', 'eSewa'),
                    ('Card', 'Card'),
                ],
                attrs={'class': 'form-control'}
            )
        }
