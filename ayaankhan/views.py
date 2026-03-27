from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def ex1(request):
    sites = ['''<h1>For Entertainment  </h1> <a href="https://www.youtube.com/"> Youtube Videos</a> ''',
             '''<h1>For Interaction  </h1> <a href="https://www.facebook.com/"> Facebook</a> ''',
             '''<h1>For Insight  </h1> <a href="https://www.ted.com/talks"> Ted Talks</a> ''',
             '''<h1>For Internship  </h1> <a href="https://www.internshala.com">Internship</a> ''']
    return HttpResponse(sites)

def analyze(request):
    djtext = request.POST.get('text', 'default')

    rp = request.POST.get('removepunc', 'off')
    fc = request.POST.get('fullcaps', 'off')
    nl = request.POST.get('newlineremover', 'off')
    es = request.POST.get('extraspaceremover', 'off')

    analyzed = djtext
    purpose = []

    if rp == "on":
        punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
        analyzed = "".join([char for char in analyzed if char not in punctuations])
        purpose.append("Removed Punctuations")

    if fc == "on":
        analyzed = analyzed.upper()
        purpose.append("Changed to Uppercase")

    if nl == "on":
        analyzed = analyzed.replace("\n", "").replace("\r", "")
        purpose.append("Removed Newlines")

    if es == "on":
        import re
        analyzed = re.sub(' +', ' ', analyzed)
        purpose.append("Removed Extra Spaces")

    if not purpose:
        return HttpResponse("Please select an option and try again.")

    params = {'purpose': ", ".join(purpose), 'analyzed_text': analyzed}
    return render(request, 'analyze.html', params)