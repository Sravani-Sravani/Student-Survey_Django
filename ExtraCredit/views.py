from django.shortcuts import render, redirect, get_object_or_404
from .models import Survey

LIKED_OPTIONS = ["Students", "Location", "Campus", "Atmosphere", "Dorm Rooms", "Sports"]
INTEREST_SOURCES = ["Friends", "Television", "Internet", "Other"]


def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request,'about.html')

def submit_survey(request):
    if request.method == 'POST':
        data = request.POST.copy()
        data['liked_most'] = ', '.join(request.POST.getlist('liked_most'))
        Survey.objects.create(
    first_name=data['first_name'],
    last_name=data['last_name'],
    street=data['street'],
    city=data['city'],
    state=data['state'],
    zip=data['zip'],
    phone=data['phone'],
    email=data['email'],
    survey_date=data['survey_date'],
    liked_most=data['liked_most'],
    interest_source=data['interest_source'],
    recommendation=data['recommendation'],
    comments=data['comments'],
    user_id=data.get('user_id', 'guest')  # optional
)
        return redirect('view_surveys')
    return render(request, 'form.html', {'edit': False,'liked_options': LIKED_OPTIONS,
        'interest_sources': INTEREST_SOURCES})


def view_surveys(request):
    user_id = request.GET.get('user_id', 'guest')
    surveys = Survey.objects.filter(user_id=user_id)
    return render(request, 'list.html', {'surveys': surveys})


def edit_survey(request, id):
    survey = get_object_or_404(Survey, pk=id)
    
    if request.method == 'POST':
        data = request.POST.copy()
        data['liked_most'] = ', '.join(request.POST.getlist('liked_most'))
        for field in data:
            if hasattr(survey, field):
                setattr(survey, field, data[field])
        survey.save()
        return redirect('view_surveys')
    
    # ✅ Convert comma-separated string to list for checkbox rendering
    if survey.liked_most:
        survey.liked_most = survey.liked_most.split(', ')

    return render(request, 'form.html', {
        'survey': survey,
        'edit': True,
        'liked_options': LIKED_OPTIONS,
        'interest_sources': INTEREST_SOURCES
    })



def delete_survey(request, id):
    survey = get_object_or_404(Survey, pk=id)
    survey.delete()
    return redirect('view_surveys')