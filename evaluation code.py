# Define the weightages of each section
section_weights = {
    "Emotional Well-Being": 0.2,
    "Social and Peer Interaction": 0.15,
    "Motivation and Attitude": 0.1,
    "Physical Health and Injury": 0.1,
    "Performance Anxiety": 0.15,
    "Balance and Stress": 0.1,
    "Self-Esteem and Confidence": 0.05,
    "Parental and Coach Expectations": 0.05,
    "Resilience and Coping": 0.05,
    "Future Goals and Aspirations": 0.05
}

# Function to calculate the average score for each section
def calculate_section_score(answers):
    return sum(answers) / len(answers)

# Function to calculate the overall PQ-LI score
def calculate_pqli_score(answers):
    sections = {
        "Emotional Well-Being": answers[:5],
        "Social and Peer Interaction": answers[5:10],
        "Motivation and Attitude": answers[10:15],
        "Physical Health and Injury": answers[15:20],
        "Performance Anxiety": answers[20:25],
        "Balance and Stress": answers[25:30],
        "Self-Esteem and Confidence": answers[30:35],
        "Parental and Coach Expectations": answers[35:40],
        "Resilience and Coping": answers[40:45],
        "Future Goals and Aspirations": answers[45:50]
    }

    total_weighted_score = 0

    for section, section_answers in sections.items():
        average_score = calculate_section_score(section_answers)
        weight = section_weights[section]
        total_weighted_score += average_score * weight

    return total_weighted_score

# Function to provide a conclusion based on the test score
def provide_conclusion(test_score):
    if test_score >= 8.5:
        return "Healthy: Excellent mental and emotional well-being."
    elif test_score >= 7.0:
        return "Not very concerning: Generally positive, but minor issues to address."
    elif test_score >= 5.5:
        return "Concerning: There are areas that require attention and improvement."
    elif test_score >= 4.0:
        return "Serious: Significant concerns, a mental health professional should be consulted."
    else:
        return "Critical: Immediate intervention is needed, seek professional help."

# Example data
answers = [
    7, 8, 6, 5, 7,  # Emotional Well-Being
    6, 5, 7, 8, 7,  # Social and Peer Interaction
    5, 6, 7, 5, 6,  # Motivation and Attitude
    7, 8, 7, 6, 5,  # Physical Health and Injury
    4, 6, 5, 7, 6,  # Performance Anxiety
    8, 7, 6, 6, 7,  # Balance and Stress
    5, 6, 5, 5, 6,  # Self-Esteem and Confidence
    7, 8, 7, 7, 6,  # Parental and Coach Expectations
    6, 7, 6, 5, 6,  # Resilience and Coping
    7, 6, 6, 7, 7   # Future Goals and Aspirations
]

# Calculate the total PQ-LI score
test_score = calculate_pqli_score(answers)
conclusion = provide_conclusion(test_score)

# Print the results
print(f"PQ-LI Score: {test_score:.2f}")
print(f"Conclusion: {conclusion}")
