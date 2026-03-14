def get_insights(organization_id):
    """
    Fetch AI insights.
    """
    return [
        { "id": "1", "type": "opportunity", "title": "High Demand for Weekend Extensions", "description": "We've detected a 45% increase in inquiries for hair extensions on Saturdays. Consider adding more staff shifts.", "metric": "+45%", "actionable": True },
        { "id": "2", "type": "warning", "title": "Increased No-Shows for Evening Cuts", "description": "Men's cuts scheduled after 6PM have a higher no-show rate this week. We recommend sending an extra SMS reminder.", "metric": "12% rate", "actionable": True },
        { "id": "3", "type": "success", "title": "Coloring Upsell Success", "description": "The AI successfully upsold conditioning treatments on 30% of coloring bookings this week.", "metric": "30% conversion", "actionable": False },
    ]
