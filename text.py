"""Screen text in three languages: English | Bengali | Hindi."""
LANGS = ["English", "বাংলা", "हिन्दी"]
T = {
 "title": "Scam Message Checker|প্রতারণা বার্তা যাচাই|धोखाधड़ी संदेश जाँच",
 "tagline": "Spot the trap before you tap.|ক্লিক করার আগে ফাঁদ চিনুন।|क्लिक करने से पहले जाल पहचानें।",
 "check_tab": "Check|যাচাই|जाँच",
 "quiz_tab": "Spot the scam|প্রতারণা ধরুন|धोखा पहचानें",
 "paste": "Paste the message|বার্তাটি এখানে লিখুন|संदेश यहाँ डालें",
 "upload": "Or upload a screenshot|অথবা স্ক্রিনশট দিন|या स्क्रीनशॉट डालें",
 "button": "Check message|বার্তা যাচাই করুন|संदेश जाँचें",
 "empty": "Add a message first.|আগে একটি বার্তা দিন।|पहले संदेश डालें।",
 "High": "High risk. Do not reply or click.|বেশি ঝুঁকি। উত্তর বা ক্লিক করবেন না।|ज़्यादा खतरा। जवाब या क्लिक न करें।",
 "Medium": "Medium risk. Verify first.|মাঝারি ঝুঁকি। আগে যাচাই করুন।|मध्यम खतरा। पहले पुष्टि करें।",
 "Low": "Low risk, but stay alert.|কম ঝুঁকি, তবু সতর্ক থাকুন।|कम खतरा, फिर भी सावधान रहें।",
 "help": "Never share an OTP or PIN. Lost money? Call 1930.|ওটিপি বা পিন কাউকে দেবেন না। টাকা গেলে ১৯৩০ নম্বরে ফোন করুন।|ओटीपी या पिन किसी को न बताएँ। पैसे गए हों तो 1930 पर फ़ोन करें।",
 "share": "Warn family on WhatsApp|পরিবারকে হোয়াটসঅ্যাপে সতর্ক করুন|परिवार को व्हाट्सऐप पर सावधान करें",
 "alert": "Careful! I got a suspicious message. Do not click links or share OTPs.|সাবধান! আমি একটি সন্দেহজনক বার্তা পেয়েছি। লিঙ্কে ক্লিক করবেন না, ওটিপি দেবেন না।|सावधान! मुझे एक संदिग्ध संदेश मिला है। लिंक पर क्लिक न करें, ओटीपी न बताएँ।",
 "scam": "Scam|প্রতারণা|धोखा",
 "genuine": "Looks genuine|আসল মনে হয়|असली लगता है",
 "right": "Correct!|ঠিক!|सही!",
 "wrong": "Not quite.|ঠিক হয়নি।|सही नहीं।",
 "ai_fail": "AI is unavailable. The rule checks still work.|এআই এখন পাওয়া যাচ্ছে না। নিয়মভিত্তিক যাচাই চলছে।|एआई अभी उपलब्ध नहीं है। नियम-आधारित जाँच चालू है।",
 "Mentions an OTP, PIN or password": "|ওটিপি, পিন বা পাসওয়ার্ডের কথা আছে|ओटीपी, पिन या पासवर्ड का ज़िक्र है",
 "Rushes or threatens you": "|তাড়া বা ভয় দেখাচ্ছে|जल्दी करने को कहता या डराता है",
 "Asks you to update bank or ID details": "|ব্যাঙ্ক বা পরিচয়ের তথ্য চাইছে|बैंक या पहचान की जानकारी माँगता है",
 "Promises money or a prize": "|টাকা বা পুরস্কারের লোভ দেখাচ্ছে|पैसे या इनाम का लालच देता है",
 "Asks for a payment": "|টাকা দিতে বলছে|भुगतान माँगता है",
 "Contains a link": "|একটি লিঙ্ক আছে|इसमें लिंक है",
 "Shortened link hides the real website": "|ছোট লিঙ্ক আসল ওয়েবসাইট লুকায়|छोटा लिंक असली वेबसाइट छिपाता है",
 "Link uses a disguised address": "|লিঙ্কের ঠিকানা ছদ্মবেশী|लिंक का पता छिपाया गया है",
 "Link may be imitating a bank or payment service": "|লিঙ্কটি ব্যাঙ্কের নকল হতে পারে|लिंक बैंक की नकल हो सकता है",
 "Link is not encrypted (http)": "|লিঙ্কটি সুরক্ষিত নয় (http)|लिंक सुरक्षित नहीं है (http)",
}


def tr(key, lang):
    return T[key].split("|")[LANGS.index(lang)] or key
