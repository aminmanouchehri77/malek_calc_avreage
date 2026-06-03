from django.shortcuts import render
from django.http import JsonResponse
import json
def welcome_view(request):
    return render(request, 'core/welcome.html')
def calculator_view(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            method = data.get('method')
            result = 0.0

            # جاوااسکریپت method را به صورت عدد (integer) ارسال می‌کند
            if method == 1:
                # استفاده از or 0 برای جلوگیری از خطای تبدیل رشته خالی به float
                mostamar1 = float(data.get('n1_mostamar') or 0)
                payani1 = float(data.get('n1_payani') or 0)
                mostamar_to_esfand = float(data.get('mostamar_esfand') or 0)
                majazi_avg = float(data.get('majazi') or 0)
                
                result = (((mostamar1 + payani1) / 2) * 0.2) + (mostamar_to_esfand * 0.7) + (majazi_avg * 0.1)

            elif method == 2:
                mostamar1 = float(data.get('n1_mostamar') or 0)
                payani1 = float(data.get('n1_payani') or 0)
                tashkhisi = float(data.get('tashkhisi') or 0)
                
                result = (((mostamar1 + payani1) / 2) * 0.6) + (tashkhisi * 0.4)

            elif method == 3:
                mostamar1 = float(data.get('n1_mostamar') or 0)
                payani1 = float(data.get('n1_payani') or 0)
                moaser = float(data.get('moaser') or 0)
                
                result = (((mostamar1 + payani1) / 2) * 0.2) + (moaser * 0.7)

            # در جاوااسکریپت شما resData.result و resData.error را می‌خوانید
            return JsonResponse({'result': round(result, 2)})

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return render(request, 'core/index.html')
