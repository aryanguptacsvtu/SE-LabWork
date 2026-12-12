class PaymentGateway:
    def charge(self, amount):
        # Imagine this calls a real external payment API
        raise NotImplementedError("Real API call")

class OrderService:
    def __init__(self, gateway: PaymentGateway):
        self.gateway = gateway   # Dependency injected via constructor

    def checkout(self, amount):
        if amount <= 0:
            return "Invalid amount"
        result = self.gateway.charge(amount)
        return f"Order successful: {result}"