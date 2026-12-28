import phonenumbers
from phonenumbers import PhoneNumberFormat

def normalize_us_phone_number(text: str) -> str:
    try:
        num = phonenumbers.parse(text, "US")
        if not phonenumbers.is_valid_number(num) or phonenumbers.region_code_for_number(num) != "US":
            raise ValueError("Not a valid US phone number")
        return phonenumbers.format_number(num, PhoneNumberFormat.E164)
    except Exception:
        raise ValueError("Not a valid US phone number")
