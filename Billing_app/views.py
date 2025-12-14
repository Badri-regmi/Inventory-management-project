from django.shortcuts import render, redirect
from django.http import HttpResponse
from Billing_app.form import BillForm
from Billing_app.models import bill

# Create your views here.
def pay(request):
    if request.method == 'POST':
        fill_form = BillForm(request.POST)
        if fill_form.is_valid():
            bill=fill_form.save()
            return redirect('topay')
        else:
            return render(request, 'client/add_Topay.html', context={'form':fill_form})
    else:
        fill_form=BillForm()
    return render(request,'client/add_Topay.html', context={'form':fill_form})


def display_topay(request):
    get_data=bill.objects.all()
    return render(request, 'Report_views/Billing_Report.html', context={'info_data':get_data})

def delete_info(request, id):
    dataframe1 = bill.objects.get(id=id)
    dataframe1.delete()
    return redirect('pay_show') 

def update_bill(request, id):
    if request.method == 'GET':
        get_info = bill.objects.get(id=id)
        update_form = BillForm(request.POST, instance=get_info)
        return render(request, 'client/update_bill.html', context={'form':update_form, 'id':id})
    if request.method == 'POST':
        get_info = bill.objects.get(id=id)
        update_form_bill=BillForm(request.POST, instance=get_info)
        if update_form_bill.is_valid():
            update_form_bill.save()
            return redirect('pay_show')
        else:
            return HttpResponse('Invalid user information')

           



def Truck_freight(request):
    return render(request, 'expenses/Truck_freight.html')
def Other(request):
    return render(request, 'expenses/Other.html')
def billing_report(request):
    return render(request, 'Report_views/Billing_Report.html')








