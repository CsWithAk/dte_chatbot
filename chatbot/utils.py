import spacy
from .models import Program

from django.core.mail import send_mail
from django.conf import settings




nlp = spacy.load("en_core_web_sm")

def process_query(query):
    doc = nlp(query.lower())
    if "fee" in query:
        # Extract university + branch (simple logic for now)
        if "cse" in query:
            uni_name = "UniversityName"
            branch = "CSE"
            try:
                program = Program.objects.get(university__name__icontains=uni_name, branch__icontains=branch)
                return f"Fee for {branch} in {uni_name} is ₹{program.yearly_fee}"
            except Program.DoesNotExist:
                return "I couldn’t find that program."
    return "I didn’t understand your query."





# Email utility
def send_admin_warning(query_type, query_text):
    """
    Send a warning email to admin when data is missing in DB.
    """
    subject = f"[DTE Chatbot] Missing Data Alert - {query_type}"
    message = f"""
Hello Admin,

The chatbot received a query that could not be answered because data was missing in the database.

Query Type: {query_type}
User Query: "{query_text}"

Please update the database with this missing information.

Regards,
DTE Chatbot System
    """

    try:
        send_mail(
            subject,
            message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.ADMIN_EMAIL],
            fail_silently=False,
        )
        print(f"✅ Email sent to admin: {settings.ADMIN_EMAIL}")
    except Exception as e:
        print(f"⚠️ Failed to send email: {e}")


        