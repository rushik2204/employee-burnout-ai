"""
Generate sample data for testing the burnout detection system
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
import random

class SampleDataGenerator:
    """Generate realistic sample data for burnout detection"""
    
    def __init__(self, seed=42):
        np.random.seed(seed)
        random.seed(seed)
        
    def generate_employee_dataset(self, n_employees=1000) -> pd.DataFrame:
        """Generate a complete dataset of employees with burnout labels"""
        
        employees = []
        
        for i in range(n_employees):
            employee = self._generate_single_employee(f"EMP{i:04d}")
            employees.append(employee)
        
        return pd.DataFrame(employees)
    
    def _generate_single_employee(self, employee_id: str) -> dict:
        """Generate data for a single employee"""
        
        # Demographics
        gender = np.random.choice(['Male', 'Female', 'Other'], p=[0.45, 0.45, 0.1])
        age = np.random.normal(35, 8)
        age_group = 'Young' if age < 30 else 'Middle' if age < 50 else 'Senior'
        department = np.random.choice(['Engineering', 'Sales', 'Marketing', 'HR', 'Finance'])
        tenure_years = np.random.exponential(3)
        tenure_group = 'New' if tenure_years < 2 else 'Experienced' if tenure_years < 5 else 'Veteran'
        
        # Generate behavioral patterns
        work_logs = self._generate_work_logs()
        messages = self._generate_messages()
        tasks = self._generate_tasks()
        calendar = self._generate_calendar()
        
        # Calculate burnout probability based on patterns
        burnout_probability = self._calculate_burnout_probability(work_logs, messages, tasks, calendar)
        is_burnout = np.random.random() < burnout_probability
        
        return {
            'employee_id': employee_id,
            'gender': gender,
            'age': age,
            'age_group': age_group,
            'department': department,
            'tenure_years': tenure_years,
            'tenure_group': tenure_group,
            'work_logs': work_logs,
            'messages': messages,
            'tasks': tasks,
            'calendar': calendar,
            'is_burnout': int(is_burnout),
            'burnout_probability': burnout_probability
        }
    
    def _generate_work_logs(self) -> list:
        """Generate work log entries"""
        logs = []
        base_date = datetime.now() - timedelta(days=30)
        
        for day in range(30):
            current_date = base_date + timedelta(days=day)
            
            # Skip some weekends (but not all - some people work weekends)
            if current_date.weekday() >= 5 and np.random.random() > 0.3:
                continue
            
            # Generate work sessions for the day
            daily_hours = np.random.normal(8.5, 2.5)
            daily_hours = max(4, min(16, daily_hours))  # Clamp between 4-16 hours
            
            # Split into sessions
            sessions = np.random.randint(1, 4)
            session_hours = np.random.dirichlet(np.ones(sessions)) * daily_hours
            
            start_hour = np.random.normal(9, 1.5)  # Start around 9 AM
            
            for session_duration in session_hours:
                session_start = current_date.replace(
                    hour=int(start_hour) % 24,
                    minute=int((start_hour % 1) * 60)
                )
                
                logs.append({
                    'timestamp': session_start.isoformat(),
                    'duration_hours': round(session_duration, 2)
                })
                
                start_hour += session_duration + np.random.exponential(0.5)  # Break between sessions
        
        return logs
    
    def _generate_messages(self) -> list:
        """Generate message/communication data"""
        messages = []
        base_date = datetime.now() - timedelta(days=30)
        
        # Generate message threads
        n_threads = np.random.poisson(20)
        
        for _ in range(n_threads):
            thread_start = base_date + timedelta(
                days=np.random.randint(0, 30),
                hours=np.random.randint(8, 18),
                minutes=np.random.randint(0, 60)
            )
            
            # Initial message
            messages.append({
                'timestamp': thread_start.isoformat(),
                'type': 'sent'
            })
            
            # Response (with some delay)
            response_delay = np.random.exponential(2)  # Hours
            response_time = thread_start + timedelta(hours=response_delay)
            
            messages.append({
                'timestamp': response_time.isoformat(),
                'type': 'response'
            })
        
        return sorted(messages, key=lambda x: x['timestamp'])
    
    def _generate_tasks(self) -> list:
        """Generate task management data"""
        tasks = []
        base_date = datetime.now() - timedelta(days=30)
        
        projects = ['ProjectA', 'ProjectB', 'ProjectC', 'ProjectD', 'Maintenance']
        
        # Generate task switches
        n_switches = np.random.poisson(50)
        
        for _ in range(n_switches):
            switch_time = base_date + timedelta(
                days=np.random.randint(0, 30),
                hours=np.random.randint(8, 18),
                minutes=np.random.randint(0, 60)
            )
            
            tasks.append({
                'timestamp': switch_time.isoformat(),
                'action': 'switch',
                'project': np.random.choice(projects)
            })
        
        return sorted(tasks, key=lambda x: x['timestamp'])
    
    def _generate_calendar(self) -> list:
        """Generate calendar/meeting data"""
        events = []
        base_date = datetime.now() - timedelta(days=30)
        
        for day in range(30):
            current_date = base_date + timedelta(days=day)
            
            # Skip weekends mostly
            if current_date.weekday() >= 5 and np.random.random() > 0.2:
                continue
            
            # Generate meetings for the day
            n_meetings = np.random.poisson(3)
            
            meeting_start = 9  # Start at 9 AM
            
            for _ in range(n_meetings):
                if meeting_start >= 17:  # Don't schedule after 5 PM usually
                    break
                
                duration = np.random.choice([0.5, 1, 1.5, 2], p=[0.3, 0.4, 0.2, 0.1])
                
                start_time = current_date.replace(
                    hour=int(meeting_start),
                    minute=int((meeting_start % 1) * 60)
                )
                end_time = start_time + timedelta(hours=duration)
                
                events.append({
                    'start_time': start_time.isoformat(),
                    'end_time': end_time.isoformat()
                })
                
                meeting_start += duration + np.random.exponential(0.5)  # Gap between meetings
        
        return events
    
    def _calculate_burnout_probability(self, work_logs, messages, tasks, calendar) -> float:
        """Calculate burnout probability based on behavioral patterns"""
        
        risk_factors = 0
        
        # Working hours analysis
        if work_logs:
            total_hours = sum(log['duration_hours'] for log in work_logs)
            avg_daily_hours = total_hours / 30
            
            if avg_daily_hours > 10:
                risk_factors += 0.3
            elif avg_daily_hours > 8.5:
                risk_factors += 0.15
        
        # Weekend work
        weekend_work = 0
        total_work = 0
        for log in work_logs:
            log_date = datetime.fromisoformat(log['timestamp'])
            total_work += log['duration_hours']
            if log_date.weekday() >= 5:
                weekend_work += log['duration_hours']
        
        if total_work > 0 and weekend_work / total_work > 0.2:
            risk_factors += 0.2
        
        # Response delays
        if len(messages) >= 2:
            delays = []
            for i in range(1, len(messages)):
                if messages[i]['type'] == 'response':
                    prev_time = datetime.fromisoformat(messages[i-1]['timestamp'])
                    curr_time = datetime.fromisoformat(messages[i]['timestamp'])
                    delay = (curr_time - prev_time).total_seconds() / 3600
                    delays.append(delay)
            
            if delays and np.mean(delays) > 4:
                risk_factors += 0.15
        
        # Meeting overload
        if calendar:
            total_meeting_hours = 0
            for event in calendar:
                start = datetime.fromisoformat(event['start_time'])
                end = datetime.fromisoformat(event['end_time'])
                total_meeting_hours += (end - start).total_seconds() / 3600
            
            avg_meeting_hours_per_day = total_meeting_hours / 30
            if avg_meeting_hours_per_day > 6:
                risk_factors += 0.2
        
        # Task switching
        if tasks:
            switches_per_day = len(tasks) / 30
            if switches_per_day > 5:
                risk_factors += 0.15
        
        # Convert to probability (sigmoid-like function)
        probability = 1 / (1 + np.exp(-5 * (risk_factors - 0.5)))
        return min(0.9, max(0.1, probability))  # Clamp between 10-90%

def main():
    """Generate and save sample dataset"""
    generator = SampleDataGenerator()
    
    print("Generating sample employee dataset...")
    dataset = generator.generate_employee_dataset(n_employees=1000)
    
    # Save to CSV
    dataset.to_csv('data/sample_employees.csv', index=False)
    print(f"Saved {len(dataset)} employee records to data/sample_employees.csv")
    
    # Print statistics
    print(f"\nDataset Statistics:")
    print(f"Total employees: {len(dataset)}")
    print(f"Burnout cases: {dataset['is_burnout'].sum()} ({dataset['is_burnout'].mean():.1%})")
    print(f"Average burnout probability: {dataset['burnout_probability'].mean():.3f}")
    
    print(f"\nDemographics:")
    print(dataset['gender'].value_counts())
    print(dataset['department'].value_counts())

if __name__ == "__main__":
    main()