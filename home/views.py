from django.http import rendor

# Create your views here.
def home_view(request):
    context={
        'title':'my protfolio',
        'name':'saniya';

    }
    return rendor(request,'home/index.html',context)
