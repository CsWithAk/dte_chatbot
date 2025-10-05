import pandas as pd
from django.core.management.base import BaseCommand
from chatbot.models import AdmissionProcess, Scholarship, AdmissionProcess
from chatbot.models import University, Program, Cutoff, Hostel, Placement




class Command(BaseCommand):
    help = "Load universities, programs, and cutoffs from CSVs"

    def handle(self, *args, **kwargs):
        # Load Universities
        df_uni = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/universities.csv")
        for _, row in df_uni.iterrows():
            University.objects.update_or_create(
                id=row["id"],
                defaults={
                    "name": row["name"],
                    "city": row["city"],
                    "contact_email": row["contact_email"],
                    "website": row["website"],
                    "phone": row["phone"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Universities loaded."))

        # Load Programs
        df_prog = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/programs.csv")
        for _, row in df_prog.iterrows():
            Program.objects.update_or_create(
                id=row["id"],
                defaults={
                    "university_id": row["university_id"],
                    "degree": row["degree"],
                    "branch": row["branch"],
                    "duration": row["duration"],
                    "yearly_fee": row["yearly_fee"],
                    "eligibility": row["eligibility"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Programs loaded."))

        # Load Cutoffs
        df_cut = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/cutoff.csv")
        for _, row in df_cut.iterrows():
            Cutoff.objects.update_or_create(
                id=row["id"],
                defaults={
                    "program_id": row["program_id"],
                    "year": row["year"],
                    "category": row["category"],
                    "cutoff_rank": row["cutoff_rank"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Cutoffs loaded."))


        # Load Scholarships
        df_sch = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/scholarships.csv")
        for _, row in df_sch.iterrows():
            Scholarship.objects.update_or_create(
                id=row["id"],
                defaults={
                    "name": row["name"],
                    "eligibility": row["eligibility"],
                    "benefits": row["benefits"],
                    "last_date": row["last_date"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Scholarships loaded."))


        # Load Admissions
        df_adm = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/admissions.csv")
        for _, row in df_adm.iterrows():
            AdmissionProcess.objects.update_or_create(
                id=row["id"],
                defaults={
                    "university_id": row["university_id"],
                    "process": row["process"],
                    "important_dates": row["important_dates"],
                    "required_documents": row["required_documents"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Admissions loaded."))

        # from chatbot.models import 

        # Load Hostels
        df_hostel = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/hostels.csv")
        for _, row in df_hostel.iterrows():
            Hostel.objects.update_or_create(
                id=row["id"],
                defaults={
                    "university_id": row["university_id"],
                    "hostel_name": row["hostel_name"],
                    "capacity": row["capacity"],
                    "fee_per_year": row["fee_per_year"],
                    "facilities": row["facilities"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Hostels loaded."))

        # Load Placements
        df_place = pd.read_csv("C:/Users/amitk/Desktop/dte_chatbot/chatbot/management/placements.csv")
        for _, row in df_place.iterrows():
            Placement.objects.update_or_create(
                id=row["id"],
                defaults={
                    "university_id": row["university_id"],
                    "year": row["year"],
                    "companies_visited": row["companies_visited"],
                    "highest_package": row["highest_package"],
                    "average_package": row["average_package"],
                    "placement_percentage": row["placement_percentage"]
                }
            )
        self.stdout.write(self.style.SUCCESS("✅ Placements loaded."))
