import pandas as pd
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from datetime import datetime

def hello(request):
    name = request.GET.get("name", "FOSSEE Intern")
    return JsonResponse({
        "message": f"Hello {name}"
    })

def time_api(request):
    now = datetime.now()
    return JsonResponse({
        "date": now.strftime("%d-%m-%Y"),
        "time": now.strftime("%H:%M:%S")
    })

@csrf_exempt
def upload_csv(request):
    if request.method == "POST" and request.FILES.get("file"):
        csv_file = request.FILES["file"]

        try:
            df = pd.read_csv(csv_file)

            result = {
                "total_equipment": len(df),
                "average_flowrate": df["Flowrate"].mean(),
                "average_pressure": df["Pressure"].mean(),
                "average_temperature": df["Temperature"].mean(),
                "type_distribution": df["Type"].value_counts().to_dict()
            }

            return JsonResponse(result)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

    return JsonResponse({"error": "Invalid request"}, status=400)