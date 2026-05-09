from django.shortcuts import render
from django.shortcuts import render,redirect,get_object_or_404
from .models import Library
def book_list(request):
	books=Library.objects.all()
	print(books)
	return render(request,'home.html',{'books':books})
def book_create(request):
    if request.method=='POST':
        Library.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            price=request.POST['price'],
            quantity=request.POST['quantity'],
            photo=request.FILES.get('photo'),    
        )
        return redirect('book_list')
    return render(request,'create_book.html')
def update_book(request, pk):
    book = get_object_or_404(Library, pk=pk)
    if request.method=='POST':
            book.title=request.POST['title']
            book.author=request.POST['author']
            book.price=request.POST['price']
            book.quantity=int(request.POST['quantity'])
            book.photo = request.FILES['photo']
            book.save()
            return redirect('book_list')
    return render(request, 'update_book.html', {'books': book})
def delete_book(request,pk):
	book=get_object_or_404(Library,pk=pk)
	if request.method=='POST':
		book.delete()
		return redirect('book_list')
	return render(request,'delete_html.html',{'books':book})

# Create your views here.
