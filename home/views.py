from django.shortcuts import render

from django.http import HttpResponse

def home(request):
    peoples =[
        {'name':'owais','age':20}, 
            {'name':'ali','age':18},
            {'name':'abdullah','age':24}
            ,{'name':'fahad','age':21},
            {'name':'azan','age':22}
    ]
    for people in peoples :
        if people['age']:
            print('yes')
    vegetables =[{'pumpkin','tomato','potatoe'}]
       
         
          
    return render(request,'home/index.html',context={'page':'Django tutorial','peoples': peoples ,'vegetables':vegetables})

def about (request):
    context={'page':'About'}
    return render(request,'home/about.html',context)


def contact (request):
    context={'page':'Contact'}
    return render(request,'home/contact.html',context)

def success_page (request):
    return HttpResponse('<h1> hey ths is successpage!\n ',print('*'*10))
