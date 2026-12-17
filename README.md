# Mental Health and Well-Being Assessment and Tracking System for Children

A research project focused on assessing and monitoring the mental health and psychological well-being of children participating in competitive sports.

## Overview

The project proposes a digital mental health assessment and tracking framework designed to identify potential psychological concerns among young athletes, including stress, anxiety, performance pressure, and burnout.

The system adapts the Pediatric Quality of Life Inventory (PQ-LI) framework to incorporate sports-specific assessment domains. It uses a weighted scoring mechanism to evaluate responses and classify overall well-being into different levels of concern.

The primary objective is to encourage early identification, continuous monitoring, and timely support through a structured, data-driven assessment approach.

## Key Features

- **Digital Mental Health Assessment:** Structured questionnaire-based assessment for children.
- **Weighted Scoring Algorithm:** Evaluates responses across ten mental health domains using predefined weights.
- **Risk Classification:** Categorizes assessment results into five levels based on the overall score.
- **Longitudinal Tracking:** Supports monitoring changes in assessment scores over time.
- **Performance Anxiety Monitoring:** Includes sports-specific psychological factors.
- **Assessment Reporting:** Provides interpretable scores and assessment conclusions.
- **Privacy Considerations:** Emphasizes data confidentiality, consent, and controlled access.

## Assessment Domains

The framework evaluates ten domains:

1. Emotional Well-Being
2. Social and Peer Interaction
3. Motivation and Attitude
4. Physical Health and Injury
5. Performance Anxiety
6. Balance and Stress
7. Self-Esteem and Confidence
8. Parental and Coach Expectations
9. Resilience and Coping
10. Future Goals and Aspirations

Each domain contains five questions, resulting in a 50-question assessment framework.

## Scoring Methodology

The assessment uses a weighted averaging algorithm.

1. Collect responses to the 50 assessment questions.
2. Divide responses into ten assessment domains.
3. Calculate the average score for each domain.
4. Multiply each domain average by its predefined weight.
5. Aggregate the weighted scores to calculate the overall assessment score.
6. Classify the result into an appropriate well-being category.

### Assessment Categories

| Score Range | Classification |
|---|---|
| 8.5 – 10 | Healthy |
| 7.0 – 8.49 | Not Very Concerning |
| 5.5 – 6.99 | Concerning |
| 4.0 – 5.49 | Serious |
| Below 4.0 | Critical |

## Technology

- **Programming Language:** Python
- **Algorithm:** Weighted Averaging and Rule-Based Classification
- **Assessment Framework:** Pediatric Quality of Life Inventory (PQ-LI)
- **Proposed Architecture:** Mobile Application, Web Application, API Gateway, Cloud Database, Cloud Storage and Analytics Services

## Repository Structure

```text
B.E-Course-Project-1/
│
├── README.md
├── evaluation code.py
│
├── Evaluation Tools.docx
├── Functional Test case.xlsx
├── eval answerd.docx
├── sample feed.docx
├── sample questions.docx
├── system of eval.docx
│
├── IEEE PAPER.docx
└── PROJECT REPORT.docx
```

## Research Documentation

The repository includes the following supporting materials:

- **PROJECT REPORT.docx:** Detailed project report covering the introduction, literature survey, methodology, framework development, algorithm, results and future enhancements.
- **IEEE PAPER.docx:** Research paper describing the proposed assessment and tracking framework.
- **Functional Test case.xlsx:** Functional testing documentation.
- **Evaluation Tools.docx:** Supporting evaluation documentation.
- **evaluation code.py:** Python-based evaluation code.
- **sample questions.docx:** Sample assessment questions.
- **sample feed.docx:** Supporting sample data.
- **system of eval.docx:** Evaluation system documentation.

## Applications

The proposed framework is intended to support:

- Parents and guardians monitoring children's well-being.
- Coaches identifying potential performance-related stress.
- Healthcare professionals reviewing assessment trends.
- Researchers studying mental health in youth sports.

## Future Enhancements

- Integration with wearable devices and physiological monitoring.
- Machine learning-based trend analysis and risk prediction.
- Mobile application and web dashboard development.
- Automated notifications and assessment reminders.
- Enhanced data visualization and longitudinal reporting.
- Multilingual and culturally adaptable assessments.

## Ethical Considerations

The project emphasizes responsible handling of children's mental health information. Parental consent, confidentiality, restricted data access, and appropriate data protection measures are important considerations.

**Disclaimer:** This framework is intended for research and preliminary well-being assessment. Its classifications are not clinical diagnoses and should not replace professional mental health evaluation.

## Sustainable Development Goal

**SDG 3 – Good Health and Well-being**

The project supports the promotion of mental health and well-being, particularly through early identification and support for children involved in competitive sports.

## Authors

- **Arshed Ayoob P P**
- **Mahadev P**

**Institution:** SRM Institute of Science and Technology  
**Department:** Computational Intelligence  
**Project Guide:** Dr. G. Tamilmani

---

*Developed as an undergraduate research project in Computer Science and Engineering with specialization in Artificial Intelligence and Machine Learning.*
