from django.shortcuts import render, get_object_or_404, redirect
from .models import Note, NoteVersion, Comment

def note_list(request):
    if request.method == "POST":
        Note.objects.create(title=request.POST.get('title'), content=request.POST.get('content'))
        return redirect('note_list')
    return render(request, 'notes.html', {'notes': Note.objects.all().order_by('-updated_at')})

def note_detail(request, pk):
    note = get_object_or_404(Note, pk=pk)
    if request.method == "POST":
        if 'comment_text' in request.POST:
            Comment.objects.create(note=note, text=request.POST.get('comment_text'))
        elif 'edit_content' in request.POST:
            # Сохраняем ТЕКУЩИЙ контент в историю перед обновлением
            NoteVersion.objects.create(note=note, content=note.content)
            note.title = request.POST.get('edit_title')
            note.content = request.POST.get('edit_content')
            note.save()
        return redirect('note_detail', pk=pk)
    return render(request, 'detail.html', {'note': note})

def rollback(request, note_pk, version_pk):
    note = get_object_or_404(Note, pk=note_pk)
    version = get_object_or_404(NoteVersion, pk=version_pk)
    NoteVersion.objects.create(note=note, content=note.content) # Сохраняем текущую версию перед откатом
    note.content = version.content
    note.save()
    return redirect('note_detail', pk=note_pk)