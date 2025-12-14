from django import forms
from Billing_app.models import bill





class BillForm(forms.ModelForm):
    class Meta:
        model = bill
        fields = '__all__'
        widgets = {
            'bill_number': forms.NumberInput(attrs={'class':'form-control'}),
            'sender_name': forms.TextInput(attrs={'class':'form-control'}),
            'reciever_name': forms.TextInput(attrs={'class':'form-control'}),
            'particular': forms.TextInput(attrs={'class':'form-control'}),
            'qty': forms.NumberInput(attrs={'class':'form-control'}),
            'amount': forms.NumberInput(attrs={'class':'form-control'}),
            'VAT_amount': forms.NumberInput(attrs={'class':'form-control'}),
            'recieve_amount': forms.NumberInput(attrs={'class':'form-control'}), 
            'status': forms.Select(attrs={'class':'form-select'}),
            
            


        }
