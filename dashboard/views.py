from django.shortcuts import render

def dashboard(request):
    context = {
        # Input Data
        'emission_volume': 27500,
        'emission_rate': 1145,
        'initial_allowances': 7500,
        'participating_companies': 220,

        # Operating Variables - Emission Stream
        'emission_rate_hourly': 1145,
        'co2_percent': 78.4,
        'nox_ppm': 312,
        'so2_ppm': 89,
        'pressure_bar': 2.1,
        'monitoring': 'Real-time',

        # Operating Variables - Policy/Market
        'cap_limit': 500000,
        'carbon_price': 34.50,
        'price_change': 1.20,
        'trading_volume': 82500,
        'allowance_dist': 'Auctioned',
        'compliance_period': 'Annual',

        # Performance Variables
        'emission_reduction': 16.2,
        'compliance_rate': 74,
        'compliant_count': 148,
        'noncompliant_count': 52,
        'economic_savings': 4.25,
        'market_efficiency': 'Stable',

        # Output
        'final_emissions': 420350,
        'carbon_credits_sold': 36500,
        'fines_penalties': 120000,
        'air_quality': 'Improved',
        'carbon_credit_rate': 3600,

        # Company Compliance
        'companies': [
            {'name': 'Melco Steel', 'status': 'PASS', 'emissions': 41200, 'limit': 50000},
            {'name': 'GreenTrans Logistics', 'status': 'FAIL', 'emissions': 68900, 'limit': 60000},
            {'name': 'EnviroPower Inc.', 'status': 'FAIL', 'emissions': 95400, 'limit': 80000},
            {'name': 'Summit Chemical', 'status': 'FAIL', 'emissions': 112000, 'limit': 100000},
            {'name': 'Oceanic Shipping', 'status': 'PASS', 'emissions': 33100, 'limit': 40000},
        ],

        # Chart data (quarterly)
        'quarters': ['Q1 2024', 'Q2 2024', 'Q3 2024', 'Q4 2024'],
        'emissions_data': [210000, 280000, 350000, 420350],
        'cap_data': [500000, 500000, 500000, 500000],
    }
    return render(request, 'dashboard/index.html', context)
