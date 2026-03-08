def get_green_recommendations(text):
    recommendations = []

    if "waste" in text:
        recommendations.append("Reduce waste by recycling and reusing materials.")

    if "energy" in text:
        recommendations.append("Save electricity by switching off unused devices.")

    if "water" in text:
        recommendations.append("Conserve water by fixing leaks and using water wisely.")

    if "environment" in text or "warming" in text:
        recommendations.append("Plant more trees and support green initiatives.")

    return recommendations