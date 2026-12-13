# Formats dates for consistency
from datetime import date 

# Creates orders class to represent an order and manage
# Order data validation and foramtting
class Orders:
    # Initialize order attributes using property setters for validation and formatting
    def __init__(self, 
                 order_id: int = None, 
                 customer_id: int = None,
                 order_date: str = None, 
                 order_status: str = "Pending", 
                 product_name: str = None, 
                 materials_fee: float = 0.0, 
                 labor_fee: float = 0.0, 
                 delivery_fee: float = 0.0, 
                 payment_date= None,
                 amount_paid: float = 0.0, 
                 payment_method: str = None,):

        
        self.order_id = order_id
        self.customer_id = customer_id
        self.order_date = order_date
        self.order_status = order_status
        self.product_name = product_name
        self.materials_fee = materials_fee
        self.labor_fee = labor_fee
        self.delivery_fee = delivery_fee
        self.payment_date = payment_date
        self.amount_paid = amount_paid
        self.payment_method = payment_method


    # Getters retrieve attribute values
    # Setters control how values are validated, formatted, and assigned
    @property
    def order_date(self):
        return self._order_date

    # Convert YYYY-MM-DD date strings into Python date object
    @order_date.setter
    def order_date(self, value):
        if value is None:
            self._order_date = None
            return

        if isinstance(value, date):
            self._order_date = value
            return

        if isinstance(value, str):
            try:
                self._order_date = date.fromisoformat(value)
                return
            except ValueError:
                raise TypeError(
                    f"'{value}' is not a valid date. Please use YYYY-MM-DD format."
                )

        raise TypeError(
            "Order date must be a date object or a string in YYYY-MM-DD format."
        )

    @property
    def materials_fee(self):
        return self._materials_fee

    # All of the fee setters verify input and convert to a decimal
    @materials_fee.setter
    def materials_fee(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Materials fee must be a numeric value.")
        
        self._materials_fee = round(float(value), 2)

    @property
    def labor_fee(self):
        return self._labor_fee

    @labor_fee.setter
    def labor_fee(self, value):
        if not isinstance(value, (int, float)): 
            raise TypeError("Labor fee must be a numeric value.")
            
        self._labor_fee = round(float(value), 2)

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Delivery fee must be a numeric value.")
                
        self._delivery_fee = round(float(value), 2)

    @property
    def total(self):
        return round(
            self._materials_fee + 
            self._labor_fee + 
            self._delivery_fee, 2
        )

    @property
    def amount_paid(self):
        return self._amount_paid

    @amount_paid.setter
    def amount_paid(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Amount paid must be a numeric value.")
                    
        self._amount_paid = round(float(value), 2)

    @property
    def balance_due(self):
        return round(
            self.total -self.amount_paid)


                    
            

