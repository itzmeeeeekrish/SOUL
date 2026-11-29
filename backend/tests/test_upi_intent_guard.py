import pytest

from app.services.upi_intent_guard import assess_upi_intent


def test_receive_refund_with_upi_pin_is_high_concern_mismatch():
    result = assess_upi_intent(
        "To receive your refund, enter your UPI PIN immediately.",
        "receive_money",
    )

    assert result["assessment"] == "intent_action_mismatch"
    assert result["concern_level"] == "high"
    assert "upi_pin_entry_requested" in result["detected_action_codes"]
    assert "not required just to receive money" in result["explanation"]


def test_receive_money_with_collect_request_approval_is_high_concern():
    result = assess_upi_intent(
        "Approve this UPI collect request to receive your cashback.",
        "receive_money",
    )

    assert result["assessment"] == "intent_action_mismatch"
    assert result["concern_level"] == "high"
    assert "collect_request_approval_requested" in result["detected_action_codes"]


def test_scanning_qr_to_receive_money_is_elevated_not_high():
    result = assess_upi_intent(
        "Scan this QR code to receive your prize money.",
        "receive_money",
    )

    assert result["assessment"] == "intent_action_mismatch"
    assert result["concern_level"] == "elevated"
    assert "qr_scan_claimed_for_receiving" in result["detected_action_codes"]
    assert "Scanning alone" in result["notice"]


def test_expected_payment_action_is_not_mislabelled_as_intent_mismatch():
    result = assess_upi_intent(
        "Enter your UPI PIN to complete the payment to the merchant.",
        "make_payment",
    )

    assert result["assessment"] == "no_intent_mismatch_detected"
    assert result["concern_level"] == "needs_user_verification"
    assert "verify the displayed receiver name" in result["safe_next_step"]


def test_protective_warning_is_not_treated_as_a_pin_request():
    result = assess_upi_intent(
        "Never enter your UPI PIN to receive money. Do not scan QR codes for refunds.",
        "receive_money",
    )

    assert result["assessment"] == "protective_warning"
    assert result["concern_level"] == "no_mismatch_detected"
    assert result["detected_action_codes"] == []


def test_no_mismatch_is_not_reported_as_proof_of_safety():
    result = assess_upi_intent(
        "Your payment status will be updated soon.",
        "receive_money",
    )

    assert result["assessment"] == "no_mismatch_detected"
    assert "does not establish" in result["explanation"]


@pytest.mark.parametrize("message,intent", [
    ("", "receive_money"),
    ("Hello", "unknown"),
    ("x" * 5001, "receive_money"),
])
def test_invalid_input_is_rejected(message, intent):
    with pytest.raises(ValueError):
        assess_upi_intent(message, intent)
