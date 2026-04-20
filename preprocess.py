import pandas as pd
import numpy as np

def load_activity_data(filepath):
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    df['ActivityDate'] = pd.to_datetime(df['ActivityDate'])
    df = df.dropna()
    df = df[df['TotalSteps'] > 0]
    return df

def load_sleep_data(filepath):
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    df['SleepDay'] = pd.to_datetime(df['SleepDay'])
    df['HoursAsleep'] = df['TotalMinutesAsleep'] / 60
    df['HoursInBed'] = df['TotalTimeInBed'] / 60
    df = df.dropna()
    return df

def load_heartrate_data(filepath):
    df = pd.read_csv(filepath)
    df.columns = df.columns.str.strip()
    df['Time'] = pd.to_datetime(df['Time'])
    df = df.dropna()
    df = df[df['Value'] > 30]
    df = df[df['Value'] < 220]
    return df

def get_weekly_summary(activity_df):
    summary = {
        'avg_steps': round(activity_df['TotalSteps'].mean()),
        'avg_calories': round(activity_df['Calories'].mean()),
        'avg_distance': round(activity_df['TotalDistance'].mean(), 2),
        'avg_active_minutes': round(activity_df['VeryActiveMinutes'].mean()),
        'total_days': len(activity_df)
    }
    return summary

def get_sleep_summary(sleep_df):
    summary = {
        'avg_hours_asleep': round(sleep_df['HoursAsleep'].mean(), 1),
        'avg_hours_in_bed': round(sleep_df['HoursInBed'].mean(), 1),
        'sleep_efficiency': round(
            (sleep_df['TotalMinutesAsleep'].sum() /
             sleep_df['TotalTimeInBed'].sum()) * 100, 1
        )
    }
    return summary

def get_heartrate_summary(hr_df):
    summary = {
        'avg_heart_rate': round(hr_df['Value'].mean()),
        'max_heart_rate': int(hr_df['Value'].max()),
        'min_heart_rate': int(hr_df['Value'].min()),
        'resting_hr': round(hr_df['Value'].quantile(0.1))
    }
    return summary