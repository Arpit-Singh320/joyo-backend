from app.services.verification_service import VerificationService


class VerificationWorker:
    def __init__(self, verification_service: VerificationService | None = None):
        self.verification_service = verification_service or VerificationService()
