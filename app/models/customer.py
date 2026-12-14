# Regular expressions (regex) for input validation and formatting
import re


# Creates customer class to represent a customer and manage
# Customer data validation and foramtting
class Customer:
    # Initialize customer attributes using property setters for validation and formatting
    def __init__(
        self,
        customer_id: int = None,
        company: str = None,
        first_name: str = None,
        last_name: str = None,
        street_address: str = None,
        street_address_line_two: str = None,
        city: str = None,
        state: str = None,
        zip_code: str = None,
        phone: str = None,
        email: str = None,
    ):

        self._customer_id = customer_id
        self.company = company
        self.first_name = first_name
        self.last_name = last_name
        self.street_address = street_address
        self.street_address_line_two = street_address_line_two
        self.city = city
        self.state = state
        self.zip_code = zip_code
        self.phone = phone
        self.email = email

    # Getters retrieve attribute values
    # Setters control how values are validated, formatted, and assigned
    @property
    def company(self):
        return self._company

    # Remove leading and trailing whitespace and for consistency apply title case
    @company.setter
    def company(self, value):
        self._company = value.strip().title() if value else None

    @property
    def first_name(self):
        return self._first_name

    # Require nonblank first and last names and standardize capitalization
    @first_name.setter
    def first_name(self, value):
        if not value or not value.strip():
            raise ValueError(
                "First name cannot be empty. Please enter the customer's first name."
            )
        self._first_name = value.strip().title()

    @property
    def last_name(self):
        return self._last_name

    # Validates input entry because this is a required value
    @last_name.setter
    def last_name(self, value):
        if not value or not value.strip():
            raise ValueError(
                "Last name cannot be empty. Please enter the customer's last name."
            )

        self._last_name = value.strip().title()

    @property
    def street_address(self):
        return self._street_address

    @street_address.setter
    def street_address(self, value):
        self._street_address = value.strip().title() if value else None

    @property
    def street_address_line_two(self):
        return self._street_address_line_two

    @street_address_line_two.setter
    def street_address_line_two(self, value):
        self._street_address_line_two = value.strip().title() if value else None

    @property
    def city(self):
        return self._city

    @city.setter
    def city(self, value):
        self._city = value.strip().title() if value else None

    @property
    def state(self):
        return self._state

    @state.setter
    def state(self, value):
        self._state = value.strip() if value else None

    @property
    def zip_code(self):
        return self._zip_code

    @zip_code.setter
    def zip_code(self, value):
        self._zip_code = value.strip() if value else None

    @property
    def phone(self):
        return self._phone

    @phone.setter
    def phone(self, value):
        if not value or not value.strip():
            raise ValueError(
                "Phone number cannot be empty. Please enter the customer's phone number."
            )

        # regex used to set teh required format for the phone number
        digits = re.sub(r"\D", "", str(value))

        if len(digits) != 10:
            raise ValueError("Phone number must be 10 numerical digits.")
        else:
            # formats the phone number into an easier to read format
            self._phone = f"({digits[:3]}) {digits[3:6]}-{digits[6:]}"

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if not value or not value.strip():
            raise ValueError(
                "Email address cannot be empty. Please enter the customer's email address."
            )

        value = value.strip()
        # Sets the required email format using a regex
        pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.]+\.[A-Za-z]{2,7}$"

        # Validates the email for consistency
        if not re.fullmatch(pattern, value):
            raise ValueError("Invalid email address format. Please try again.")
        else:
            self._email = value.strip().lower()
