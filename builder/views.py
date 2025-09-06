from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.http import HttpResponse
from django.template.loader import get_template
from django.conf import settings
from io import BytesIO
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from .models import Resume
from .forms import ResumeForm, UserRegisterForm


def home(request):
    return render(request, 'builder/index.html')


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserRegisterForm()
    return render(request, 'builder/register.html', {'form': form})


@login_required
def dashboard(request):
    resumes = Resume.objects.filter(user=request.user)
    return render(request, 'builder/dashboard.html', {'resumes': resumes})


@login_required
def resume_create(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            return redirect('resume_preview', pk=resume.pk)
    else:
        form = ResumeForm()
    return render(request, 'builder/resume_form.html', {'form': form, 'title': 'Create Resume'})


@login_required
def resume_edit(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            return redirect('resume_preview', pk=resume.pk)
    else:
        form = ResumeForm(instance=resume)
    return render(request, 'builder/resume_form.html', {'form': form, 'title': 'Edit Resume'})


@login_required
def resume_preview(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    return render(request, 'builder/resume_preview.html', {
        'resume': resume,
        'education_list': resume.get_education_list(),
        'experience_list': resume.get_experience_list(),
        'projects_list': resume.get_projects_list(),
        'certifications_list': resume.get_certifications_list(),
        'skills_list': resume.get_skills_list(),
    })


@login_required
def resume_delete(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        resume.delete()
        return redirect('dashboard')
    return render(request, 'builder/resume_confirm_delete.html', {'resume': resume})


@login_required
def resume_download_pdf(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)

    # Create a file-like buffer to receive PDF data
    buffer = BytesIO()

    # Create the PDF object, using the buffer as its "file"
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                            rightMargin=72, leftMargin=72,
                            topMargin=72, bottomMargin=18)

    # Container for the 'Flowable' objects
    elements = []

    # Get default styles
    styles = getSampleStyleSheet()

    # Create custom styles with unique names
    resume_title_style = ParagraphStyle(
        name='ResumeTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=6,
        alignment=1,  # center
        fontName='Helvetica-Bold'
    )

    resume_heading_style = ParagraphStyle(
        name='ResumeHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=6,
        spaceBefore=12,
        fontName='Helvetica-Bold'
    )

    resume_body_style = ParagraphStyle(
        name='ResumeBody',
        parent=styles['BodyText'],
        fontSize=10,
        spaceAfter=6
    )

    resume_small_style = ParagraphStyle(
        name='ResumeSmall',
        parent=styles['BodyText'],
        fontSize=9,
        spaceAfter=3
    )

    # Resume content
    elements.append(Paragraph(resume.full_name, resume_title_style))
    elements.append(Spacer(1, 0.1 * inch))

    # Contact info
    contact_info = f"{resume.email} | {resume.phone} | {resume.address}"
    elements.append(Paragraph(contact_info, resume_small_style))
    elements.append(Spacer(1, 0.2 * inch))

    # Objective
    if resume.objective:
        elements.append(Paragraph("Objective", resume_heading_style))
        elements.append(Paragraph(resume.objective, resume_body_style))
        elements.append(Spacer(1, 0.1 * inch))

    # Education
    if resume.education:
        elements.append(Paragraph("Education", resume_heading_style))
        for edu in resume.get_education_list():
            edu_text = f"<b>{edu['degree']}</b>, {edu['institution']} ({edu['year']})<br/>{edu['description']}"
            elements.append(Paragraph(edu_text, resume_body_style))
            elements.append(Spacer(1, 0.05 * inch))
        elements.append(Spacer(1, 0.1 * inch))

    # Experience
    if resume.experience:
        elements.append(Paragraph("Experience", resume_heading_style))
        for exp in resume.get_experience_list():
            exp_text = f"<b>{exp['job_title']}</b>, {exp['company']} ({exp['duration']})<br/>{exp['description']}"
            elements.append(Paragraph(exp_text, resume_body_style))
            elements.append(Spacer(1, 0.05 * inch))
        elements.append(Spacer(1, 0.1 * inch))

    # Skills
    if resume.skills:
        elements.append(Paragraph("Skills", resume_heading_style))
        skills_text = ", ".join(resume.get_skills_list())
        elements.append(Paragraph(skills_text, resume_body_style))
        elements.append(Spacer(1, 0.1 * inch))

    # Projects
    if resume.projects:
        elements.append(Paragraph("Projects", resume_heading_style))
        for proj in resume.get_projects_list():
            proj_text = f"<b>{proj['name']}</b> ({proj['technologies']})<br/>{proj['description']}"
            elements.append(Paragraph(proj_text, resume_body_style))
            elements.append(Spacer(1, 0.05 * inch))
        elements.append(Spacer(1, 0.1 * inch))

    # Certifications
    if resume.certifications:
        elements.append(Paragraph("Certifications", resume_heading_style))
        for cert in resume.get_certifications_list():
            cert_text = f"<b>{cert['name']}</b>, {cert['issuer']} ({cert['year']})"
            elements.append(Paragraph(cert_text, resume_body_style))
            elements.append(Spacer(1, 0.05 * inch))

    # Build PDF
    doc.build(elements)

    # File response
    buffer.seek(0)
    response = HttpResponse(buffer, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="{resume.title.replace(" ", "_")}.pdf"'

    return response