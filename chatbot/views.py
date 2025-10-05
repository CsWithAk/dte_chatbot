import re
import uuid
from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Program, Cutoff, Hostel, Placement, ChatUser, Scholarship, AdmissionProcess
from .utils import send_admin_warning


def home(request):
    return render(request, "index.html")


# Common branch synonyms
BRANCH_SYNONYMS = {
    "cse": "computer science",
    "cs": "computer science",
    "it": "information technology",
    "ece": "electronics",
    "mech": "mechanical engineering",
    "civil": "civil engineering",
    "eee": "electrical engineering"
}

# University short forms
UNI_SYNONYMS = {
    "poornima": "poornima college of engineering",
    "mnit": "malaviya national institute of technology jaipur",
    "jecrc": "jecrc university",
    "ecb": "engineering college bikaner",
    "bkbit": "bk birla institute of engineering and technology"
}


@api_view(['POST'])
def register_user(request):
    data = request.data
    name = (data.get("name") or "").strip()
    email = (data.get("email") or "").strip()
    mobile = (data.get("mobile") or "").strip()
    role = (data.get("role") or "student").strip().lower()

    if not name or not mobile:
        return Response({"error": "Name and mobile are required."}, status=400)

    if not re.match(r'^\d{10}$', mobile):
        return Response({"error": "Mobile number must be 10 digits."}, status=400)

    # Save user in DB
    user = ChatUser.objects.create(
        name=name,
        email=email,
        mobile=mobile,
        role=role
    )

    return Response({
        "token": user.token,
        "name": user.name,
        "mobile": user.mobile,
        "role": user.role
    })


@api_view(['POST'])
def chat(request):
    user_message = request.data.get("message", "").lower()

    # Detect year in message
    year_match = re.search(r"(20\d{2})", user_message)
    year = int(year_match.group(1)) if year_match else None

    # Detect branch
    branch = None
    for key, value in BRANCH_SYNONYMS.items():
        if key in user_message:
            branch = value
            break

    # Detect university
    uni_name = None
    for key, value in UNI_SYNONYMS.items():
        if key in user_message:
            uni_name = value
            break

    # --- Fee Query ---
    if "fee" in user_message:
        if uni_name and branch:
            program = Program.objects.filter(
                university__name__icontains=uni_name,
                branch__icontains=branch
            ).first()
            if program:
                return Response({
                    "reply": f"The yearly fee for {branch.title()} at {uni_name.title()} is ₹{program.yearly_fee}."
                })
            else:
                # ⚠️ Send email if missing
                send_admin_warning("Fee", user_message)
                return Response({"reply": f"⚠️ Sorry, fee details not available for {branch} at {uni_name}."})
        else:
            return Response({"reply": "⚠️ Please mention both university and branch for fee details."})

    # --- Cutoff Query ---
    elif "cutoff" in user_message:
        if uni_name and branch:
            cutoffs = Cutoff.objects.filter(
                program__university__name__icontains=uni_name,
                program__branch__icontains=branch
            )
            if cutoffs.exists():
                text = "\n".join([f"{c.year} ({c.category}): {c.cutoff_rank}" for c in cutoffs])
                return Response({"reply": f"Cutoff ranks for {branch.title()} at {uni_name.title()}:\n{text}"})
            else:
                send_admin_warning("Cutoff", user_message)
                return Response({"reply": f"⚠️ No cutoff data available for {branch} at {uni_name}."})
        else:
            return Response({"reply": "⚠️ Please mention both university and branch for cutoff details."})

    # --- Scholarship Query ---
    elif "scholarship" in user_message:
        scholarships = Scholarship.objects.all()
        if scholarships.exists():
            text = "\n\n".join([
                f"🎓 {s.name}\nEligibility: {s.eligibility}\nBenefits: {s.benefits}\nLast Date: {s.last_date or 'N/A'}"
                for s in scholarships
            ])
            return Response({"reply": f"Here are some scholarships:\n\n{text}"})
        else:
            send_admin_warning("Scholarship", user_message)
            return Response({"reply": "⚠️ No scholarship information available right now."})

    # --- Admission Query ---
    elif "admission" in user_message:
        if uni_name:
            admission = AdmissionProcess.objects.filter(
                university__name__icontains=uni_name
            ).first()
            if admission:
                reply = (
                    f"📌 Admission process for {uni_name.title()}:\n"
                    f"{admission.process}\n\n"
                    f"📅 Important Dates: {admission.important_dates}\n\n"
                    f"🗂 Required Documents: {admission.required_documents}"
                )
                return Response({"reply": reply})
            else:
                send_admin_warning("Admission", user_message)
                return Response({"reply": f"⚠️ Admission details not available for {uni_name.title()}."})
        else:
            return Response({"reply": "⚠️ Please specify the university for admission details."})

    # --- Hostel Query ---
    elif "hostel" in user_message:
        if uni_name:
            hostels = Hostel.objects.filter(university__name__icontains=uni_name)
            if hostels.exists():
                text = "\n\n".join([
                    f"🏨 {h.hostel_name}\nCapacity: {h.capacity}\nFee/Year: ₹{h.fee_per_year}\nFacilities: {h.facilities}"
                    for h in hostels
                ])
                return Response({"reply": f"Hostel information for {uni_name.title()}:\n\n{text}"})
            else:
                send_admin_warning("Hostel", user_message)
                return Response({"reply": f"⚠️ No hostel information available for {uni_name.title()}."})
        else:
            return Response({"reply": "⚠️ Please specify the university for hostel details."})

    # --- Placement Query ---
    elif "placement" in user_message:
        if uni_name:
            placements = Placement.objects.filter(university__name__icontains=uni_name).order_by("-year")
            if placements.exists():
                text = "\n\n".join([
                    f"📊 Year: {p.year}\nCompanies: {p.companies_visited}\nHighest: {p.highest_package}\nAverage: {p.average_package}\nPlacement %: {p.placement_percentage}%"
                    for p in placements
                ])
                return Response({"reply": f"Placement records for {uni_name.title()}:\n\n{text}"})
            else:
                send_admin_warning("Placement", user_message)
                return Response({"reply": f"⚠️ No placement data available for {uni_name.title()}."})
        else:
            return Response({"reply": "⚠️ Please specify the university for placement details."})

    # --- Fallback ---
    else:
        return Response({
            "reply": "I can answer about fees, cutoffs, admissions, scholarships, hostels, and placements. Example: 'What is the admission process for MNIT?' or 'Show me scholarships.'"
        })
