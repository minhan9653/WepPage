from django.shortcuts import redirect, render

from .forms import InquiryForm


def home(request):
    return render(request, "website/home.html")


def service(request):
    return render(request, "website/service.html")


def portfolio(request):
    return render(request, "website/portfolio.html")


def pricing(request):
    return render(request, "website/pricing.html")


def faq(request):
    return render(request, "website/faq.html")


def contact(request):
    if request.method == "POST":
        form = InquiryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("website:contact_success")
    else:
        form = InquiryForm()

    return render(request, "website/contact.html", {"form": form})


def contact_success(request):
    return render(request, "website/contact_success.html")

