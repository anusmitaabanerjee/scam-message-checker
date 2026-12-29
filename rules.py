"""Rule-based scam checks. Add your own patterns to RULES."""
import re

# (warning shown to the user, points, pattern)
RULES = [
    ("Mentions an OTP, PIN or password", 3,
     r"\b(?:otp|pin|cvv|password)\b|ওটিপি|ओटीपी"),
    ("Rushes or threatens you", 2,
     r"\b(?:urgent(?:ly)?|immediately|blocked|suspended|expires?|within 24 hours)\b|এখনই|বন্ধ হয়ে|तुरंत|बंद हो"),
    ("Asks you to update bank or ID details", 3,
     r"\b(?:kyc|pan card|aadhaar|verify your account)\b|কেওয়াইসি|केवाईसी"),
    ("Promises money or a prize", 3,
     r"\b(?:lottery|prize|winner|won|cashback|reward)\b|লটারি|পুরস্কার|लॉटरी|इनाम"),
    ("Asks for a payment", 3,
     r"\b(?:registration fee|processing fee|send money|pay now)\b"),
    ("Contains a link", 2,
     r"(?:https?://|www\.)\S+|\b(?:bit\.ly|tinyurl\.com)/\S+"),
]


def check(message):
    """Return (risk level, warnings, spans of suspicious text)."""
    score, warnings, spans = 0, [], []
    for warning, points, pattern in RULES:
        matches = list(re.finditer(pattern, message, re.IGNORECASE))
        if matches:
            score += points
            warnings.append(warning)
            spans += [m.span() for m in matches]
    risk = "High" if score >= 5 else "Medium" if score >= 2 else "Low"
    return risk, warnings, sorted(spans)


OFFICIAL = ("sbi.co.in", "onlinesbi.sbi", "hdfcbank.com", "icicibank.com",
            "paytm.com", ".bank.in", ".gov.in")
SHORT = ("bit.ly", "tinyurl.com", "t.co", "cutt.ly", "is.gd")


def link_warnings(message):
    """Return (points, warnings) for risky-looking links."""
    found = {}
    for url in re.findall(r"(?:https?://|www\.)\S+|\b(?:bit\.ly|tinyurl\.com)/\S+", message, re.I):
        url = url.lower().rstrip(".,!)")
        host = re.sub(r"^https?://|^www\.", "", url).split("/")[0].split("?")[0]
        official = "@" not in host and any(
            host == d.lstrip(".") or host.endswith("." + d.lstrip(".")) for d in OFFICIAL)
        if host in SHORT:
            found["Shortened link hides the real website"] = 3
        if re.fullmatch(r"[\d.]+(:\d+)?", host) or "@" in host:
            found["Link uses a disguised address"] = 3
        if not official and re.search(r"sbi|hdfc|icici|paytm|kyc|bank", host):
            found["Link may be imitating a bank or payment service"] = 3
        if url.startswith("http://"):
            found["Link is not encrypted (http)"] = 1
    return sum(found.values()), list(found)


def assess(message):
    risk, warnings, spans = check(message)
    points, extra = link_warnings(message)
    if points >= 3:
        risk = "High"
    return risk, warnings + extra, spans
