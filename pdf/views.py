from django.shortcuts import render,redirect
import pdfkit
from .models import Resuem
from django.http import HttpResponse
from django.template import loader
import re
from django.template.loader import render_to_string
from weasyprint import HTML
from django.conf import settings

def AddResuemView(request):
    error=None
    number=None
    number_age=None
    context=None
    if request.method == 'POST':
        name=request.POST.get('name')
        last_name=request.POST.get('last_name')
        age=request.POST.get('age')
        phone_number=request.POST.get('phone_number')
        education=request.POST.get('education','').strip()
        biography=request.POST.get('biography','').strip()
        sumuury=request.POST.get('sumuury','').strip()

        request.session['name']=name
        request.session['last_name']=last_name
        request.session['age']=age
        request.session['phone_number']=phone_number
        request.session['education']=education
        request.session['biography']=biography
        request.session['sumuury']=sumuury

        context={
            'session_name':request.session.get('name'),
            'session_last_name':request.session.get('last_name'),
            'session_age':request.session.get('age'),
            'session_phone_number':request.session.get('phone_number'),
            'session_biography':request.session.get('biography'),
            'session_education':request.session.get('education'),
            'session_sumuury':request.session.get('sumuury')
        }
        


        pattern=  r'^[a-zA-Z ]+$'


        name_check=bool(re.match(pattern,name))
        last_name_check=bool(re.match(pattern , last_name))
        try:
            number=int(phone_number)
            number_age=int(age)

        except ValueError:
            pass

        if name =='' or last_name=='' or age=='' or phone_number=='' or not education or not biography or not sumuury:
            error='please dont leave any field empty.'
            
        elif name_check is False or last_name_check is False:
            error='enter your name correctly.'
            del request.session['name']
            del request.session['last_name']
           

        elif not number_age or not len(age)==2:
            error='enter A valid age.'

            del request.session['age']
           

        elif not number or not len(phone_number)==11:
            error='please enter a valid phone number.'
            del request.session['phone_number']

       

        else:
            Resuem.objects.create(
                    name=name,
                    last_name=last_name,
                    age=age,
                    phone_number=phone_number,
                    education=education,
                    biography=biography,
                    sumuury=sumuury
                )
            request.session.flush()
            return redirect('list')

                  
    return render(request,'pdf/resume.html',{'error':error,'context':context})



def ResumListView(request):
    resume_list=Resuem.objects.all()

    if request.method == 'POST':
        id=request.POST.get('id')
        resume=Resuem.objects.get(id=id)
        context ={
            'resume':resume
        }
        html= render_to_string('pdf/pdf.html' ,context)
        
        pdf = HTML(string=html).write_pdf()
       
        response = HttpResponse(pdf,content_type='application/pdf')
        response['Content-Disposition'] = 'attachment'
        filename= "resume.pdf"
        return response


    
    return render(request,'pdf/resume_list.html',{'resume_list':resume_list})



