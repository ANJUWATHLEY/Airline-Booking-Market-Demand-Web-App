from django.shortcuts import render
import requests
import pandas as pd
from datetime import datetime, timedelta
import random

def home(request):
    api_key = "ac7a72fd7f6cf57116ae0b60059affaa"
    url = f"http://api.aviationstack.com/v1/flights?access_key={api_key}&limit=100"

    try:
        response = requests.get(url)
        data = response.json()

        flights_raw = data.get("data", [])
        flight_list = []

        for f in flights_raw:
            # Simulate different dates across 5 days
            random_days = random.randint(0, 4)
            simulated_date = (datetime.now() + timedelta(days=random_days)).isoformat()

            flight_list.append({
                "airline": f["airline"]["name"],
                "flight_no": f["flight"]["iata"],
                "from": f["departure"]["airport"],
                "to": f["arrival"]["airport"],
                "status": f["flight_status"],
                "price": f.get("price", random.randint(100, 500)),  # simulate price if not present
                "date": simulated_date  # use fake date for testing
            })

        df = pd.DataFrame(flight_list)

        # Apply filters from request
        from_filter = request.GET.get('from', '').strip().lower()
        to_filter = request.GET.get('to', '').strip().lower()
        status_filter = request.GET.get('status', '').strip().lower()

        if from_filter:
            df = df[df['from'].str.lower().str.contains(from_filter)]
        if to_filter:
            df = df[df['to'].str.lower().str.contains(to_filter)]
        if status_filter:
            df = df[df['status'].str.lower().str.contains(status_filter)]

        filtered_flights = df.to_dict(orient='records')

        # Top routes
        route_counts_df = df.groupby(['from', 'to']).size().reset_index(name='count')
        top_routes = route_counts_df.sort_values('count', ascending=False).head(5).to_dict(orient='records')

        # Price stats
        price_stats = {
            "min_price": df["price"].min() if not df.empty else 0,
            "max_price": df["price"].max() if not df.empty else 0,
            "avg_price": round(df["price"].mean(), 2) if not df.empty else 0
        }

        # Demand trends
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        df['date_only'] = df['date'].dt.date

        # Check variation
        print("Unique Dates Found:", df['date_only'].unique())

        demand_periods_series = df['date_only'].value_counts().sort_index().head(5)
        demand_periods = demand_periods_series.to_dict()

        # Chart data
        route_labels = [f"{r['from']} → {r['to']}" for r in top_routes]
        route_counts = [r['count'] for r in top_routes]
        demand_labels = [str(k) for k in demand_periods.keys()]
        demand_values = list(demand_periods.values())

        return render(request, "flights/index.html", {
            "flights": filtered_flights,
            "top_routes": top_routes,
            "price_stats": price_stats,
            "demand_periods": demand_periods,
            "route_labels": route_labels,
            "route_counts": route_counts,
            "demand_labels": demand_labels,
            "demand_values": demand_values,
            "request": request,
        })

    except Exception as e:
        print(f"Error: {e}")
        return render(request, "flights/index.html", {
            "flights": [],
            "top_routes": [],
            "price_stats": {},
            "demand_periods": {},
            "route_labels": [],
            "route_counts": [],
            "demand_labels": [],
            "demand_values": [],
            "request": request,
        })
