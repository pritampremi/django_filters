from django.shortcuts import render

# Create your views here.

def filters(request):
    import datetime
    date=datetime.datetime.now()
    d={'data':'this Is BUILT IN filters','c':10,'date':date}
    return render(request,'filters.html',d)

def userfilters(request):
    d={'data':'THIS is User DEFINED filTER'}
    return render(request,'userfilters.html',d)