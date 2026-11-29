from django.contrib import messages
from websiteurl.models import UserWebsite,supportTicket
from django.shortcuts import render,redirect

def home(request):    
    return render(request,"home.html")

def upload_website(request):
    if request.method == 'POST':
        site=UserWebsite.objects.create(
            user=request.user if request.user.is_authenticated else None,
            site_name=request.POST.get('site_name'),
            html_file=request.FILES.get('html_file'),
            css_file=request.FILES.get('css_file'),
            js_file=request.FILES.get('js_file'),
        )
        if not request.user.is_authenticated:
            guest_list=request.session.get('guest_portfolios',[])
            guest_list.append(site.unique_id)
            request.session['guest_portfolios'] = guest_list
            request.session.modified = True
            messages.success(request, f"Project '{site.site_name}' is live!")
        return redirect('dashboard')
    return render(request, 'upload.html')

def password(request):
    return render(request,"password_change.html")

def account(request):
    return render(request,"account.html")
def delete_site(request):
    return render(request,"delete.html")

def login(request):
    return render(request,"login.html")

def register(request):
    return render(request,"register.html")

def logout(request):
    return render(request,"logout.html")

def browser(request):
    query=request.GET.get('search')
    if query:
        recent_site=UserWebsite.objects.filter(site_name__icontains=query).order_by('-created_at')
    else:
        recent_site=UserWebsite.objects.all().order_by('-created_at')[:6]
    return render(request,'search.html',{'recent_site':recent_site,'query':query})
    

def dashboard(request):    
    if request.user.is_authenticated:
        websites = UserWebsite.objects.filter(user=request.user).order_by('-created_at')
        tickets = supportTicket.objects.filter(user=request.user).order_by('-created_at')
    else:
        guest_ids = request.session.get('guest_portfolios', [])
        websites = UserWebsite.objects.filter(unique_id__in=guest_ids).order_by('-created_at')
        tickets = None
    return render(request, 'dashboard.html', {'websites': websites,'tickets': tickets})

def contact_support(request):
    if request.method == "POST":
        supportTicket.objects.create(
            user=request.user if request.user.is_authenticated else None,
            email=request.POST.get('email'),
            subject=request.POST.get('subject'),
            message=request.POST.get('message')
        )
        messages.success(request, "Ticket submitted to admin.")
        return redirect('support')
    return render(request, 'contact.html')









