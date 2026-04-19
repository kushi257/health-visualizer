import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

def calculate_health_score(activity_summary, sleep_summary, hr_summary):
    score = 0

    # Steps score (max 25)
    steps = activity_summary['avg_steps']
    if steps >= 10000:
        score += 25
    elif steps >= 7500:
        score += 20
    elif steps >= 5000:
        score += 15
    elif steps >= 2500:
        score += 10
    else:
        score += 5

    # Sleep score (max 25)
    sleep = sleep_summary['avg_hours_asleep']
    if 7 <= sleep <= 9:
        score += 25
    elif 6 <= sleep < 7 or 9 < sleep <= 10:
        score += 18
    elif 5 <= sleep < 6:
        score += 10
    else:
        score += 5

    # Heart rate score (max 25)
    rhr = hr_summary['resting_hr']
    if rhr < 60:
        score += 25
    elif rhr < 70:
        score += 20
    elif rhr < 80:
        score += 15
    elif rhr < 90:
        score += 10
    else:
        score += 5

    # Active minutes score (max 25)
    active_min = activity_summary['avg_active_minutes']
    if active_min >= 30:
        score += 25
    elif active_min >= 20:
        score += 18
    elif active_min >= 10:
        score += 12
    else:
        score += 5

    return score

def get_risk_level(health_score):
    if health_score >= 75:
        return 'Low'
    elif health_score >= 50:
        return 'Medium'
    else:
        return 'High'

def detect_anomalies(hr_df):
    values = hr_df['Value'].values.reshape(-1, 1)
    model = IsolationForest(contamination=0.05, random_state=42)
    hr_df = hr_df.copy()
    hr_df['anomaly'] = model.fit_predict(values)
    anomalies = hr_df[hr_df['anomaly'] == -1]
    return anomalies[['Time', 'Value']].head(5).to_dict(orient='records')

def generate_insights(activity_summary, sleep_summary, hr_summary, health_score):
    insights = []

    # Steps insights
    steps = activity_summary['avg_steps']
    if steps < 5000:
        insights.append({
            'category': 'Activity',
            'severity': 'High',
            'observation': f"Your average daily steps are {steps:,} which is below the recommended 10,000.",
            'recommendation': 'Try taking short walks every hour. Aim to increase steps by 500 per day.'
        })
    elif steps < 7500:
        insights.append({
            'category': 'Activity',
            'severity': 'Medium',
            'observation': f"Your average daily steps are {steps:,}. You are close to a healthy range.",
            'recommendation': 'Add a 20-minute evening walk to reach the 10,000 step goal.'
        })
    else:
        insights.append({
            'category': 'Activity',
            'severity': 'Low',
            'observation': f"Great job! Your average daily steps are {steps:,}.",
            'recommendation': 'Maintain this activity level and consider adding strength training.'
        })

    # Sleep insights
    sleep = sleep_summary['avg_hours_asleep']
    efficiency = sleep_summary['sleep_efficiency']
    if sleep < 6:
        insights.append({
            'category': 'Sleep',
            'severity': 'High',
            'observation': f"You are averaging only {sleep} hours of sleep. This is below the healthy range of 7-9 hours.",
            'recommendation': 'Set a fixed sleep schedule. Avoid screens 1 hour before bed.'
        })
    elif sleep > 9:
        insights.append({
            'category': 'Sleep',
            'severity': 'Medium',
            'observation': f"You are sleeping {sleep} hours on average which may indicate fatigue or low activity.",
            'recommendation': 'Increase physical activity during the day to improve sleep efficiency.'
        })
    else:
        insights.append({
            'category': 'Sleep',
            'severity': 'Low',
            'observation': f"Your sleep duration of {sleep} hours is within the healthy range.",
            'recommendation': f"Your sleep efficiency is {efficiency}%. Keep maintaining a consistent bedtime."
        })

    # Heart rate insights
    rhr = hr_summary['resting_hr']
    avg_hr = hr_summary['avg_heart_rate']
    if rhr > 90:
        insights.append({
            'category': 'Heart Rate',
            'severity': 'High',
            'observation': f"Your resting heart rate of {rhr} bpm is elevated. Normal range is 60-100 bpm.",
            'recommendation': 'Practice deep breathing exercises. Reduce caffeine and consult a doctor if persistent.'
        })
    elif rhr > 75:
        insights.append({
            'category': 'Heart Rate',
            'severity': 'Medium',
            'observation': f"Your resting heart rate of {rhr} bpm is slightly above optimal.",
            'recommendation': 'Regular aerobic exercise like jogging or cycling can lower resting heart rate.'
        })
    else:
        insights.append({
            'category': 'Heart Rate',
            'severity': 'Low',
            'observation': f"Excellent! Your resting heart rate of {rhr} bpm indicates good cardiovascular health.",
            'recommendation': 'Continue your current activity routine to maintain heart health.'
        })

    # Calories
    calories = activity_summary['avg_calories']
    if calories < 1500:
        insights.append({
            'category': 'Calories',
            'severity': 'Medium',
            'observation': f"Your average calorie burn is {calories} kcal/day which is relatively low.",
            'recommendation': 'Incorporate more movement into your day — stairs, walking meetings, stretching breaks.'
        })
    else:
        insights.append({
            'category': 'Calories',
            'severity': 'Low',
            'observation': f"You are burning an average of {calories} kcal per day.",
            'recommendation': 'Ensure your calorie intake matches your activity level for balanced energy.'
        })

    return insights

def generate_alerts(anomalies, sleep_summary, hr_summary):
    alerts = []

    if len(anomalies) > 0:
        alerts.append({
            'type': 'Heart Rate Anomaly',
            'severity': 'Critical',
            'message': f"Detected {len(anomalies)} abnormal heart rate readings in your recent data.",
            'action': 'Review your heart rate data and consult a doctor if you experienced symptoms.'
        })

    if sleep_summary['avg_hours_asleep'] < 6:
        alerts.append({
            'type': 'Sleep Deprivation',
            'severity': 'Warning',
            'message': f"Chronic sleep deprivation detected. Averaging {sleep_summary['avg_hours_asleep']} hours per night.",
            'action': 'Prioritize sleep. Chronic deprivation increases risk of heart disease and diabetes.'
        })

    if hr_summary['resting_hr'] > 90:
        alerts.append({
            'type': 'Elevated Resting Heart Rate',
            'severity': 'Warning',
            'message': f"Resting heart rate of {hr_summary['resting_hr']} bpm is consistently elevated.",
            'action': 'Monitor closely and consider a medical checkup if it persists for more than a week.'
        })

    return alerts