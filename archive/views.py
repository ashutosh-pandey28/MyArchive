from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Document, Collection
from django.core.paginator import Paginator
from django.views.decorators.http import require_POST

def index(request):
    query = request.GET.get('q', '')
    
    # Base queries
    collections = Collection.objects.all().order_by('-created_at')
    # We need a reference to ALL documents to filter categories later
    all_documents = Document.objects.all().order_by('-uploaded_at') 

    # --- IF SEARCHING: Keep existing logic (Single List) ---
    if query:
        collections = collections.filter(name__icontains=query)
        documents = all_documents.filter(
            Q(title__icontains=query) | 
            Q(extracted_text__icontains=query)
        )
        
        paginator = Paginator(documents, 12)
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)

        if request.htmx:
            return render(request, 'partials/document_list.html', {'page_obj': page_obj})

        return render(request, 'index.html', {
            'collections': collections,
            'page_obj': page_obj,
            'is_search': True  # Use this in HTML to hide categories when searching
        })

    # --- IF NOT SEARCHING: Show Dashboard Categories ---
    else:
        # 1. Recent 5 Files (Any type, Any folder)
        recent_files = all_documents[:5]

        # 2. Images (Filter by extension)
        images = all_documents.filter(
            Q(file__endswith='.jpg') | 
            Q(file__endswith='.jpeg') | 
            Q(file__endswith='.png') |
            Q(file__endswith='.gif') |
            Q(file__endswith='.webp')
        )

        # 3. PDFs
        pdfs = all_documents.filter(file__endswith='.pdf')

        # 4. Videos
        videos = all_documents.filter(
            Q(file__endswith='.mp4') | 
            Q(file__endswith='.webm') | 
            Q(file__endswith='.mkv') | 
            Q(file__endswith='.mov')
        )

        return render(request, 'index.html', {
            'collections': collections,
            'recent_files': recent_files,
            'images': images,
            'pdfs': pdfs,
            'videos': videos,
            'is_search': False # Flag to show the dashboard layout
        })

def folder_detail(request, pk):
    folder = get_object_or_404(Collection, pk=pk)
    documents = folder.documents.all().order_by('-uploaded_at')
    return render(request, 'folder_detail.html', {'folder': folder, 'documents': documents})

def upload_document(request):
    if request.method == 'POST' and request.FILES.getlist('files'):
        # Check if user provided a "Batch Title" (Folder Name)
        batch_title = request.POST.get('title', '').strip()
        collection = None

        if batch_title:
            # Create Folder or Get existing one
            collection, created = Collection.objects.get_or_create(name=batch_title)

        for file in request.FILES.getlist('files'):
            # If in folder -> use filename as title
            # If loose -> use filename as title
            doc_title = file.name 
            
            Document.objects.create(
                file=file, 
                title=doc_title, 
                collection=collection # Will be None if batch_title was empty
            )
        return redirect('index')
    return redirect('index')

def document_detail(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    return render(request, 'detail.html', {'doc': doc})
@require_POST
def delete_document(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    doc.delete()
    return redirect('index')