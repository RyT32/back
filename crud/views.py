from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.contrib import messages
from .models import Post

def posts(request):
	posts = Post.objects.all()
	return render(request, 'index.html', context={'posts':posts})

def post_add(request):
	return render(request, 'post_add.html', context={})

def post_post(request):
	title = request.POST['title']
	body = request.POST['body']
	post = Post(title=title, body=body)
	post.save()
	messages.success(request, 'The Post has been added successfully.')
	return HttpResponseRedirect('/posts/')

def post_edit(request,id):
	post = get_object_or_404(Post, pk=id)
	return render(request, 'post_edit.html', context={"post":post})

def post_edit_post(request):
	post = get_object_or_404(Post, pk=request.POST['id'])
	post.title = request.POST['title']
	post.body = request.POST['body']
	post.save()
	messages.success(request, 'The post has been updated successfully.')
	return HttpResponseRedirect('/posts/')

def post_delete(request,id):
	post = get_object_or_404(Post, pk=id)
	post.delete()
	messages.success(request, 'The post has been deleted successfully.')
	return HttpResponseRedirect('/posts/')