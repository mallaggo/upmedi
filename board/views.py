from django.shortcuts import render,get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .models import Com2File, Com1File
from django.http import FileResponse, Http404
from .models import (
    Com2,
    Com2_movie,
    Com1_movie,
    Com1_board,
    Programming,
    ProgrammingFile,
)
from .forms import Com2Form, Com1Form, ProgrammingForm




@login_required(login_url='who:login')
def com2_list(request):

    com2_movie_list = Com2_movie.objects.all().order_by('-created_at')
    document_list = Com2.objects.all().order_by('-created_at')

    # 페이지네이터: 한 페이지에 10개씩
    paginator = Paginator(document_list, 10)

    # 현재 페이지 번호 가져오기 (?page=2 이런 식으로 들어옴)
    page_number = request.GET.get('page')

    # 해당 페이지의 객체들
    page_obj = paginator.get_page(page_number)

    # 템플릿으로 전달
    return render(request, 'community2/com2_list.html', {'com2_movie_list': com2_movie_list,'page_obj': page_obj})



def com2_detail(request, pk):
    doc = get_object_or_404(Com2, pk=pk)
    return render(request, 'community2/com2_detail.html', {'doc': doc})

# def validate_file_size(value):
#     max_size = 5 * 1024 * 1024  # 5MB
#     if value.size > max_size:
#         raise ValidationError(f'파일 크기는 최대 {max_size / (1024*1024)}MB까지 허용됩니다.')

def send_download(file_field):
    if not file_field:
        raise Http404("파일을 찾을 수 없습니다.")

    filename = file_field.name.rsplit('/', 1)[-1]

    return FileResponse(
        file_field.open('rb'),
        as_attachment=True,
        filename=filename
    )


def com2_file_download(request, pk):
    attachment = get_object_or_404(Com2File, pk=pk)
    return send_download(attachment.file)


def com1_file_download(request, pk):
    attachment = get_object_or_404(Com1File, pk=pk)
    return send_download(attachment.file)

def com2_upload(request):
    if request.method == 'POST':
        form = Com2Form(request.POST, request.FILES)

        if form.is_valid():
            doc = form.save()

            for uploaded_file in form.cleaned_data['files']:
                Com2File.objects.create(
                    document=doc,
                    file=uploaded_file
                )

            return redirect('board:com2_list')
    else:
        form = Com2Form()

    return render(
        request,
        'community2/com2_upload.html',
        {'form': form}
    )


@login_required(login_url='who:login')
def com1_list(request):

    com1_movie_list = Com1_movie.objects.all().order_by('-created_at')
    com1_board_list = Com1_board.objects.all().order_by('-created_at')

    # 페이지네이터: 한 페이지에 10개씩
    paginator = Paginator(com1_board_list, 10)

    # 현재 페이지 번호 가져오기 (?page=2 이런 식으로 들어옴)
    page_number = request.GET.get('page')

    # 해당 페이지의 객체들
    page_obj = paginator.get_page(page_number)

    # 템플릿으로 전달
    return render(request, 'comwhal1/com1_list.html', {'com1_movie_list': com1_movie_list,'page_obj': page_obj})

def com1_detail(request, pk):
    doc = get_object_or_404(Com1_board, pk=pk)
    return render(request, 'comwhal1/com1_detail.html', {'doc': doc})


def com1_upload(request):
    if request.method == 'POST':
        form = Com1Form(request.POST, request.FILES)

        if form.is_valid():
            doc = form.save()

            for uploaded_file in form.cleaned_data['files']:
                Com1File.objects.create(
                    document=doc,
                    file=uploaded_file
                )

            return redirect('board:com1_list')
    else:
        form = Com1Form()

    return render(
        request,
        'comwhal1/com1_upload.html',
        {'form': form}
    )


@login_required(login_url='who:login')
def py_list(request):

    language = request.GET.get('language')

    if language:
        document_list = Programming.objects.filter(
            language=language
        ).order_by('-created_at')
    else:
        document_list = Programming.objects.all().order_by('-created_at')

    paginator = Paginator(document_list, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'pystudy/pytable.html',
        {
            'page_obj': page_obj,
            'selected_language': language,
        }
    )

def programming_upload(request):
    if request.method == 'POST':
        form = ProgrammingForm(request.POST, request.FILES)

        if form.is_valid():
            doc = form.save()

            for uploaded_file in form.cleaned_data['files']:
                ProgrammingFile.objects.create(
                    document=doc,
                    file=uploaded_file
                )

            return redirect('board:py_list')
    else:
        form = ProgrammingForm()

    return render(
        request,
        'pystudy/programming_upload.html',
        {'form': form}
    )

def programming_detail(request, pk):
    doc = get_object_or_404(Programming, pk=pk)

    return render(
        request,
        'pystudy/programming_detail.html',
        {'doc': doc}
    )

def programming_file_download(request, pk):
    attachment = get_object_or_404(ProgrammingFile, pk=pk)

    return send_download(attachment.file)