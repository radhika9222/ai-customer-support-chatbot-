from chatbot import get_response, preprocess_text


# Test 1: Order tracking
def test_order_tracking():
    response = get_response("How can I track my order?")
    assert "track your order" in response.lower()


# Test 2: Refund
def test_refund():
    response = get_response("How do I get a refund?")
    assert "refund" in response.lower()


# Test 3: Product return
def test_product_return():
    response = get_response("How can I return a product?")
    assert "return" in response.lower()


# Test 4: Payment methods
def test_payment_methods():
    response = get_response("What payment methods do you accept?")
    assert "upi" in response.lower()


# Test 5: Greeting
def test_greeting():
    response = get_response("Hello")
    assert "welcome" in response.lower()


# Test 6: Unknown question
def test_unknown_question():
    response = get_response("What is the weather today?")
    assert "couldn't understand" in response.lower()


# Test 7: Empty question
def test_empty_question():
    response = get_response("")
    assert "please enter a question" in response.lower()


# Test 8: Text preprocessing
def test_preprocessing():
    result = preprocess_text("How can I track my Orders?")
    assert result == "track order"


# Test 9: Delivery information
def test_delivery_information():
    response = get_response("How long does delivery take?")
    assert "3 to 5 business days" in response.lower()


# Test 10: Business hours
def test_business_hours():
    response = get_response("What are your business hours?")
    assert "monday to saturday" in response.lower()

    
