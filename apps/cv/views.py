from django.views.generic import DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required
from .models import CV, Experience

class CVEditView(LoginRequiredMixin, DetailView):
    model = CV
    template_name = 'cv/cv_edit.html'
    context_object_name = 'cv'

    def get_queryset(self):
        # Ensure user can only edit their own CVs
        return CV.objects.filter(user=self.request.user)

@login_required
def create_cv(request):
    cv = CV.objects.create(user=request.user, title="My New CV")
    return redirect('cv:editor', pk=cv.id)

@login_required
def get_experience(request, pk):
    exp = get_object_or_404(Experience, pk=pk, cv__user=request.user)
    return render(request, 'cv/partials/experience_item.html', {'exp': exp})

@login_required
@require_http_methods(["GET", "POST"])
def edit_experience(request, pk):
    exp = get_object_or_404(Experience, pk=pk, cv__user=request.user)
    
    if request.method == "POST":
        # Simple manual form handling for speed
        exp.company_uz = request.POST.get('company_uz')
        exp.position_uz = request.POST.get('position_uz')
        # Handle dates properly (skipping full validation for demo speed)
        sd = request.POST.get('start_date')
        if sd: exp.start_date = sd
        ed = request.POST.get('end_date')
        if ed: exp.end_date = ed
        
        exp.save()
        
        # Trigger an event to update the preview pane!
        response = render(request, 'cv/partials/experience_item.html', {'exp': exp})
        response['HX-Trigger'] = 'updatePreview' 
        return response
    
    return render(request, 'cv/partials/experience_form.html', {'exp': exp})

@login_required
@require_http_methods(["DELETE"])
def delete_experience(request, pk):
    exp = get_object_or_404(Experience, pk=pk, cv__user=request.user)
    exp.delete()
    return HttpResponse("")

@login_required
@require_http_methods(["POST"])
def reorder_experience(request, pk):
    """
    Expects POST data: ids[] = [1, 3, 2] (list of IDs in new order)
    """
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    id_list = request.POST.getlist('ids[]')
    
    if not id_list:
        # Sortable sometimes sends without [] depending on config, check both
        id_list = request.POST.getlist('ids')
    
    # Update order in bulk or loop
    for index, exp_id in enumerate(id_list):
        if exp_id:
            qs = Experience.objects.filter(id=exp_id, cv=cv)
            qs.update(order=index)
    
    # Return updated list to ensure consistency, or just 200 OK
    # Here we return nothing or the list container to refresh UI
    # For now, just OK, and let HTMX update if needed by trigger, 
    # but Drag&Drop update is usually visual-first.
    # To be safe, let's trigger a preview update.
    response = HttpResponse("OK")
    response['HX-Trigger'] = 'updatePreview'
    return response

@login_required
def add_experience(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    # Create empty experience
    exp = Experience.objects.create(cv=cv)
    # Return the form for editing immediately
    return render(request, 'cv/partials/experience_form.html', {'exp': exp})

@login_required
def preview_cv(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    return render(request, 'cv/partials/cv_preview.html', {'cv': cv})

@login_required
def download_cv_pdf(request, pk):
    cv = get_object_or_404(CV, pk=pk, user=request.user)
    
    # Render HTML from template
    html_string = render(request, 'cv/pdf/classic.html', {'cv': cv}).content.decode('utf-8')
    
    # Generate PDF
    try:
        # Import locally to avoid top-level dependency issues if not installed
        from weasyprint import HTML
        
        # Create HttpResponse with PDF mime type
        response = HttpResponse(content_type='application/pdf')
        response['Content-Disposition'] = f'attachment; filename="CV_{cv.user.username}.pdf"'
        
        HTML(string=html_string, base_url=request.build_absolute_uri()).write_pdf(response)
        return response
        
    except Exception as e:
        print(f"PDF Generation Error: {e}")
        # Fallback to HTML download
        response = HttpResponse(html_string, content_type='text/html')
        response['Content-Disposition'] = f'attachment; filename="CV_{cv.user.username}.html"'
        return response

