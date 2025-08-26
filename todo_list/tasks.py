from celery import shared_task
from django.core.mail import send_mail

@shared_task
def send_task_created_email(task_title):
    send_mail(
        subject="Yeni tapsiriq elave olundu!",
        message=f"Yeni tapsiriq yaradildi: {task_title}",
        from_email="eldar6251@gmail.com",
        recipient_list=["liyev7773@gmail.com"],
        fail_silently=False
    )