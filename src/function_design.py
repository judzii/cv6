def analyze_password(
        password,
        min_length = 8,
        require_digit = True,
        require_upper = True,
        require_symbol = False,
        banned_words = None
):
    if banned_words is None:
        banned_words = ['heslo', 'password', '1234']
    missing =[]
    total_rules = 0
    passed = 0

    total_rules += 1
    if len(password) >= min_length:
        passed += 1
    else:
        missing.append("min_length")

    if require_digit:
        total_rules += 1
        if any(c.isdigit() for c in password):
            passed += 1
        else:
            missing.append('digit')

    if require_upper:
        total_rules += 1
        if any(c.isupper() for c in password):
            passed += 1
        else:
            missing.append('upper')

    if require_symbol:
        total_rules += 1
        symbols = '!@#$%^&*()-_=+[]{};:,.?'
        if any(c in symbols for c in password):
            passed += 1
        else:
            missing.append('symbol')

    total_rules += 1
    if any(word in password.lower() for word in banned_words):
        missing.append("banned_word")
    else:
        passed += 1

    is_strong = (passed == total_rules)
    score_percent = int((passed / total_rules) * 100)

    return is_strong, score_percent, missing


print(analyze_password('ABC5674994!!'))