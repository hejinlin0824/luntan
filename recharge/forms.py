# recharge/forms.py
from django import forms

class RechargeForm(forms.Form):
    amount = forms.DecimalField(
        label="充值金额 (元)",
        min_value=0.01,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'placeholder': '例如: 100.00',
            'style': 'width: 100%; padding: 10px; font-size: 1.2em;'
        })
    )