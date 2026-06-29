from django.shortcuts import render, redirect

from . import util
import markdown2
import random


def index(request):
    return render(request, "encyclopedia/index.html", {
        "entries": util.list_entries()
    })


def entry(request, title):
    content = util.get_entry(title)
    if content is None:
        return render(request, "encyclopedia/error.html",{
            "message":"The requested page was not found."
        })
    
    html_content = markdown2.markdown(content)

    return render(request, "encyclopedia/entry.html",{
            "title": title,
            "content": html_content

        })

def search(request):
    query = request.GET.get("q")
    if query is None or query == "":
        return render(request, "encyclopedia/search.html",{
            "query": query,
            "results": []
        })
    
    entries = util.list_entries()
    for entry in entries:
        if query.lower() == entry.lower():
            return redirect("entry", title=entry)
           
    results = []

    for entry in entries:
        if query.lower() in entry.lower():
            results.append(entry)
    return render(request, "encyclopedia/search.html",{
            "query": query,
            "results": results
        })



def newpg(request):
    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        content = request.POST.get("content", "").strip()

        if not (title and content):
            return render(request, "encyclopedia/error.html",{
            "message":"Title and Content cannot be empty."
        })

        if util.get_entry(title) is not None:
            return render(request, "encyclopedia/error.html",{
            "message":"An entry with this tile already exists."
        })

        util.save_entry(title, content)
        return redirect("entry", title=title)
    return render( request, "encyclopedia/new.html")

def edit(request, title):
    if request.method == "POST":
        content = request.POST.get("content", "").strip()

        if not content:
            return render(request, "encyclopedia/error.html",{
            "message":"Content cannot be empty."
        })

        util.save_entry(title, content)
        return redirect("entry", title = title)
        
    content = util.get_entry(title)
    
    if content is None:
        return render(request, "encyclopedia/error.html",{
            "message":"The requested page was not found."
        })
    
   

    return render(request, "encyclopedia/edit.html",{
            "title": title,
            "content": content

        })

def randompg(request):
    entries = util.list_entries()
    title  = random.choice(entries)
    return redirect("entry", title = title)





