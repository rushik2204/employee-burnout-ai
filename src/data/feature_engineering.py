"""
Feature Engineering for Burnout Detection
Extracts behavioral patterns from work data
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple

class BurnoutFeatureExtractor:
    """Extract burnout risk features from behavioral work data"""
    
    def __init__(self):
        self.feature_names = [
            'avg_daily_hours', 'weekend_work_ratio', 'late_night_hours',
            'avg_response_delay_hours', 'response_delay_variance',
            'task_switches_per_hour', 'context_switch_frequency',
            'meeting_density', 'calendar_overload_score',
            'work_life_balance_score', 'productivity_trend'
        ]
    
    def extract_features(self, employee_data: Dict) -> Dict[str, float]:
        """Extract all burnout risk features from employee behavioral data"""
        features = {}
        
        # Working hours patterns
        features.update(self._extract_working_hours_features(employee_data.get('work_logs', [])))
        
        # Communication patterns
        features.update(self._extract_communication_features(employee_data.get('messages', [])))
        
        # Task management patterns
        features.update(self._extract_task_features(employee_data.get('tasks', [])))
        
        # Calendar patterns
        features.update(self._extract_calendar_features(employee_data.get('calendar', [])))
        
        return features
    
    def _extract_working_hours_features(self, work_logs: List[Dict]) -> Dict[str, float]:
        """Extract features from working hours data"""
        if not work_logs:
            return {f: 0.0 for f in ['avg_daily_hours', 'weekend_work_ratio', 'late_night_hours']}
        
        df = pd.DataFrame(work_logs)
        df['date'] = pd.to_datetime(df['timestamp'])
        df['hour'] = df['date'].dt.hour
        df['weekday'] = df['date'].dt.weekday
        
        # Average daily working hours
        daily_hours = df.groupby(df['date'].dt.date)['duration_hours'].sum()
        avg_daily_hours = daily_hours.mean()
        
        # Weekend work ratio
        weekend_hours = df[df['weekday'] >= 5]['duration_hours'].sum()
        total_hours = df['duration_hours'].sum()
        weekend_work_ratio = weekend_hours / total_hours if total_hours > 0 else 0
        
        # Late night work (after 10 PM or before 6 AM)
        late_night_work = df[(df['hour'] >= 22) | (df['hour'] <= 6)]['duration_hours'].sum()
        late_night_hours = late_night_work / total_hours if total_hours > 0 else 0
        
        return {
            'avg_daily_hours': avg_daily_hours,
            'weekend_work_ratio': weekend_work_ratio,
            'late_night_hours': late_night_hours
        }
    
    def _extract_communication_features(self, messages: List[Dict]) -> Dict[str, float]:
        """Extract features from communication patterns"""
        if not messages:
            return {f: 0.0 for f in ['avg_response_delay_hours', 'response_delay_variance']}
        
        df = pd.DataFrame(messages)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Response delay analysis
        response_delays = []
        for i in range(1, len(df)):
            if df.iloc[i]['type'] == 'response':
                delay = (df.iloc[i]['timestamp'] - df.iloc[i-1]['timestamp']).total_seconds() / 3600
                response_delays.append(delay)
        
        if response_delays:
            avg_response_delay = np.mean(response_delays)
            response_delay_variance = np.var(response_delays)
        else:
            avg_response_delay = response_delay_variance = 0.0
        
        return {
            'avg_response_delay_hours': avg_response_delay,
            'response_delay_variance': response_delay_variance
        }
    
    def _extract_task_features(self, tasks: List[Dict]) -> Dict[str, float]:
        """Extract features from task management patterns"""
        if not tasks:
            return {f: 0.0 for f in ['task_switches_per_hour', 'context_switch_frequency']}
        
        df = pd.DataFrame(tasks)
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        
        # Task switching frequency
        task_switches = len(df[df['action'] == 'switch'])
        total_hours = (df['timestamp'].max() - df['timestamp'].min()).total_seconds() / 3600
        task_switches_per_hour = task_switches / total_hours if total_hours > 0 else 0
        
        # Context switching (different project/category switches)
        context_switches = 0
        for i in range(1, len(df)):
            if df.iloc[i]['project'] != df.iloc[i-1]['project']:
                context_switches += 1
        
        context_switch_frequency = context_switches / len(df) if len(df) > 0 else 0
        
        return {
            'task_switches_per_hour': task_switches_per_hour,
            'context_switch_frequency': context_switch_frequency
        }
    
    def _extract_calendar_features(self, calendar_events: List[Dict]) -> Dict[str, float]:
        """Extract features from calendar patterns"""
        if not calendar_events:
            return {f: 0.0 for f in ['meeting_density', 'calendar_overload_score', 
                                   'work_life_balance_score', 'productivity_trend']}
        
        df = pd.DataFrame(calendar_events)
        df['start_time'] = pd.to_datetime(df['start_time'])
        df['end_time'] = pd.to_datetime(df['end_time'])
        df['duration'] = (df['end_time'] - df['start_time']).dt.total_seconds() / 3600
        
        # Meeting density (meetings per day)
        daily_meetings = df.groupby(df['start_time'].dt.date).size()
        meeting_density = daily_meetings.mean()
        
        # Calendar overload score (based on back-to-back meetings and long days)
        total_meeting_hours = df['duration'].sum()
        working_days = len(daily_meetings)
        avg_meeting_hours_per_day = total_meeting_hours / working_days if working_days > 0 else 0
        
        # Overload if >6 hours of meetings per day
        calendar_overload_score = min(avg_meeting_hours_per_day / 6.0, 1.0)
        
        # Work-life balance score (meetings outside business hours)
        business_hours_meetings = df[
            (df['start_time'].dt.hour >= 9) & (df['start_time'].dt.hour <= 17)
        ]
        work_life_balance_score = len(business_hours_meetings) / len(df) if len(df) > 0 else 1.0
        
        # Productivity trend (focus time between meetings)
        productivity_trend = 1.0 - calendar_overload_score  # Simplified metric
        
        return {
            'meeting_density': meeting_density,
            'calendar_overload_score': calendar_overload_score,
            'work_life_balance_score': work_life_balance_score,
            'productivity_trend': productivity_trend
        }