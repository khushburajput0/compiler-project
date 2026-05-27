import schedule
import time

def notify(message):
    print(f'[NOTIFICATION] {message}')

def job_08_00():
    notify("Good Morning!")

schedule.every().day.at("08:00").do(job_08_00)

print('Automation is running!')
while True:
    schedule.run_pending()
    time.sleep(30)