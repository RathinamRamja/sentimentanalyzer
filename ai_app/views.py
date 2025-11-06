from django.shortcuts import render

# Create your views here.

from django.shortcuts import render
from django.http import JsonResponse
from .services import SentimentAnalyzer

def index(request):
    """Main page with sentiment analysis form"""
    return render(request, 'analyzer/index.html')

def analyze_sentiment(request):
    """API endpoint to analyze sentiment"""
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        
        if not text:
            return JsonResponse({
                'error': 'Please enter some text to analyze'
            })
        
        if len(text) > 1000:
            return JsonResponse({
                'error': 'Text is too long. Please limit to 1000 characters.'
            })
        
        # Analyze sentiment
        result = SentimentAnalyzer.analyze_sentiment(text)
        print('result1',result)
        explanations = SentimentAnalyzer.get_sentiment_explanation(
            result['polarity'], 
            result['subjectivity']
        )
        
        result['explanations'] = explanations
        print('result',result)
        print('explanations',explanations)
        
        return JsonResponse(result)
    
    return JsonResponse({'error': 'Only POST method allowed'})