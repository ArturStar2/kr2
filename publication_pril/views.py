from django.shortcuts import render, redirect
from .models import Publication, Author, Journal


def index(request):
    publications = Publication.objects.all()
    authors = Author.objects.all()
    journals = Journal.objects.all()

    author_id = request.GET.get('author')
    if author_id:
        publications = publications.filter(authors=author_id)

    search = request.GET.get('search')
    if search:
        publications = publications.filter(title__icontains=search)

    if request.method == 'POST':
        title = request.POST.get('title')
        date = request.POST.get('date')
        journal_id = request.POST.get('journal')
        author_ids = request.POST.getlist('authors')

        journal = Journal.objects.get(id=journal_id)
        publication = Publication.objects.create(
            title=title,
            date=date,
            journal=journal
        )
        publication.authors.set(author_ids)

        return redirect('/')

    return render(request, 'index.html', {
        'publications': publications,
        'authors': authors,
        'journals': journals
    })