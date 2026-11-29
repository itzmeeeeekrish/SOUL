"""UPI intent-action mismatch checks for a user-described payment scenario.

This is a narrow, advisory rules module. It does not connect to a UPI app,
inspect a QR code, verify a payee, or authorise/block a transaction.
"""

import re


RECEIVE_CONTEXT = re.compile(
    r"\b(?:receive|receiving|to get|get|collect|incoming|credited|credit|"
    r"refund|cashback|cash back|prize|reward|money back)\b",
    re.IGNORECASE,
)
PIN_REQUEST = re.compile(
    r"\b(?:enter|type|input|submit|provide|share|tell|confirm|verify|use)\b"
    r".{0,55}\b(?:upi[\s-]?pin|pin)\b|"
    r"\b(?:upi[\s-]?pin|pin)\b.{0,55}"
    r"\b(?:enter|type|input|submit|provide|share|tell|confirm|verify|use)\b",
    re.IGNORECASE,
)
COLLECT_APPROVAL = re.compile(
    r"\b(?:approve|accept|authorise|authorize|confirm|pay)\b.{0,55}"
    r"\bcollect\s+request\b|"
    r"\bcollect\s+request\b.{0,55}"
    r"\b(?:approve|accept|authorise|authorize|confirm|pay)\b",
    re.IGNORECASE,
)
QR_TO_RECEIVE = re.compile(
    r"\bscan\b.{0,35}\b(?:the\s+)?qr(?:\s+code)?\b.{0,65}"
    r"\b(?:receive|refund|cashback|cash\s+back|prize|reward|money)\b|"
    r"\b(?:receive|refund|cashback|cash\s+back|prize|reward|money)\b"
    r".{0,65}\bscan\b.{0,35}\b(?:the\s+)?qr(?:\s+code)?\b",
    re.IGNORECASE,
)
PROTECTIVE_WARNING = re.compile(
    r"\b(?:never|do\s+not|don't|dont|avoid)\b.{0,75}"
    r"\b(?:enter|type|share|tell|provide|scan|approve|accept)\b.{0,55}"
    r"\b(?:upi[\s-]?pin|pin|qr(?:\s+code)?|collect\s+request)\b|"
    r"\b(?:no|not|required\s+to|not\s+required\s+to)\b.{0,40}"
    r"\b(?:upi[\s-]?pin|pin)\b.{0,45}\b(?:receive|receiving|incoming)\b",
    re.IGNORECASE,
)


def assess_upi_intent(message, user_intent):
    """Compare a user's stated goal with payment actions requested in text.

    user_intent must be one of: receive_money, make_payment, not_sure.
    The result is advisory only and does not inspect any live UPI transaction.
    """
    cleaned = str(message or "").strip()
    allowed_intents = {"receive_money", "make_payment", "not_sure"}
    if not cleaned:
        raise ValueError("Message text must not be blank.")
    if len(cleaned) > 5000:
        raise ValueError("Message text must be at most 5000 characters.")
    if user_intent not in allowed_intents:
        raise ValueError(
            "user_intent must be receive_money, make_payment or not_sure."
        )

    source_guidance = [
        {
            "issuer": "National Payments Corporation of India",
            "title": "UPI Frequently Asked Questions",
            "url": "https://www.npci.org.in/what-we-do/upi/faqs",
        },
        {
            "issuer": "National Payments Corporation of India",
            "title": "UPI Fraud Awareness",
            "url": "https://www.npci.org.in/fraud-awareness",
        },
        {
            "issuer": "BHIM UPI",
            "title": "BHIM FAQ — collect requests",
            "url": "https://www.bhimupi.org.in/faq-s.html",
        },
    ]

    # A message warning people not to enter a PIN to receive money must not
    # itself be treated as an instruction to enter the PIN.
    if PROTECTIVE_WARNING.search(cleaned):
        return {
            "feature": "upi_intent_action_guard_v1",
            "assessment": "protective_warning",
            "concern_level": "no_mismatch_detected",
            "user_intent": user_intent,
            "detected_action_codes": [],
            "explanation": (
                "The supplied text appears to warn against sharing/entering a "
                "UPI PIN or approving/scanning a payment action. SOUL did not "
                "treat this warning as a request to make a payment."
            ),
            "safe_next_step": (
                "Continue to use your official UPI app. Never disclose your "
                "UPI PIN to another person."
            ),
            "notice": (
                "This text-only check does not verify a sender, QR code, payee, "
                "payment screen or transaction. It is not proof that anything is safe."
            ),
            "official_guidance": source_guidance,
        }

    pin_requested = bool(PIN_REQUEST.search(cleaned))
    collect_approval_requested = bool(COLLECT_APPROVAL.search(cleaned))
    qr_receive_requested = bool(QR_TO_RECEIVE.search(cleaned))
    receive_context = bool(RECEIVE_CONTEXT.search(cleaned))

    action_codes = []
    if pin_requested:
        action_codes.append("upi_pin_entry_requested")
    if collect_approval_requested:
        action_codes.append("collect_request_approval_requested")
    if qr_receive_requested:
        action_codes.append("qr_scan_claimed_for_receiving")

    expects_incoming_money = user_intent == "receive_money" or (
        user_intent == "not_sure" and receive_context
    )
    authorises_payment = pin_requested or collect_approval_requested

    if expects_incoming_money and authorises_payment:
        return {
            "feature": "upi_intent_action_guard_v1",
            "assessment": "intent_action_mismatch",
            "concern_level": "high",
            "user_intent": user_intent,
            "detected_action_codes": action_codes,
            "explanation": (
                "You indicated that you expect to receive money, but the text "
                "asks you to enter a UPI PIN or approve a collect request. "
                "Those steps authorise a UPI payment from the account approving "
                "the request; they are not required just to receive money."
            ),
            "safe_next_step": (
                "Do not enter your UPI PIN or approve the collect request to "
                "receive a refund, prize or incoming payment. Cancel the request "
                "and verify independently in your official UPI app or with your bank."
            ),
            "notice": (
                "This is a mismatch warning based on the user's stated intent "
                "and message wording, not proof that the sender is fraudulent. "
                "SOUL does not inspect or block a live transaction."
            ),
            "official_guidance": source_guidance,
        }

    if expects_incoming_money and qr_receive_requested:
        return {
            "feature": "upi_intent_action_guard_v1",
            "assessment": "intent_action_mismatch",
            "concern_level": "elevated",
            "user_intent": user_intent,
            "detected_action_codes": action_codes,
            "explanation": (
                "You indicated that you expect to receive money, but the text "
                "asks you to scan a QR code for that purpose. In UPI, scanning "
                "a payer's QR is normally part of initiating a payment; it is "
                "not needed simply to receive money."
            ),
            "safe_next_step": (
                "Do not scan a QR code on the assumption that it will credit "
                "money to you. Verify the payment method in your official UPI app."
            ),
            "notice": (
                "Scanning alone is not the same as authorising a debit. This "
                "text-only check does not inspect the QR destination or a live "
                "payment screen."
            ),
            "official_guidance": source_guidance,
        }

    if user_intent == "make_payment":
        return {
            "feature": "upi_intent_action_guard_v1",
            "assessment": "no_intent_mismatch_detected",
            "concern_level": "needs_user_verification",
            "user_intent": user_intent,
            "detected_action_codes": action_codes,
            "explanation": (
                "The requested payment authorisation may match your stated "
                "intention to make a payment. This check has not verified the "
                "receiver, amount, QR destination or legitimacy of the request."
            ),
            "safe_next_step": (
                "Before approving, verify the displayed receiver name, UPI ID "
                "and amount in your official UPI app. Cancel if any detail is unexpected."
            ),
            "notice": (
                "A matching intent does not prove that a payment request is safe. "
                "SOUL does not inspect or block a live transaction."
            ),
            "official_guidance": source_guidance,
        }

    return {
        "feature": "upi_intent_action_guard_v1",
        "assessment": "no_mismatch_detected",
        "concern_level": "needs_user_verification",
        "user_intent": user_intent,
        "detected_action_codes": action_codes,
        "explanation": (
            "The supplied text did not contain a configured mismatch between "
            "receiving money and authorising a payment. This does not establish "
            "that the request or sender is safe."
        ),
        "safe_next_step": (
            "If you are expecting money, you should not need to enter your UPI "
            "PIN or approve a collect request to receive it. Verify unexpected "
            "instructions through your official UPI app or bank."
        ),
        "notice": (
            "This is a limited text-pattern check. It does not verify a sender, "
            "QR code, payee, payment screen or transaction."
        ),
        "official_guidance": source_guidance,
    }
