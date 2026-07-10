"""
translations.py
User-facing strings in English, Hindi, Gujarati, Spanish.
To add a language: copy the "en" block under a new key.
"""

LANGUAGES = {
    "en": "English",
    "hi": "हिंदी",
    "gu": "ગુજરાતી",
    "es": "Español",
}

UI = {
    "en": {"continue": "Continue", "back": "Back", "generate_plan": "Generate My Plan",
           "saving": "Saving...", "select": "Select an option...",
           "step_of": "Step {step} of {total}", "interview_label": "Financial Interview"},
    "hi": {"continue": "आगे बढ़ें", "back": "वापस", "generate_plan": "मेरी योजना बनाएं",
           "saving": "सहेजा जा रहा है...", "select": "विकल्प चुनें...",
           "step_of": "चरण {step} / {total}", "interview_label": "वित्तीय साक्षात्कार"},
    "gu": {"continue": "આગળ વધો", "back": "પાછળ", "generate_plan": "મારી યોજના બનાવો",
           "saving": "સાચવી રહ્યા છીએ...", "select": "વિકલ્પ પસંદ કરો...",
           "step_of": "પગલું {step} / {total}", "interview_label": "નાણાકીય ઇન્ટરવ્યૂ"},
    "es": {"continue": "Continuar", "back": "Atrás", "generate_plan": "Generar mi plan",
           "saving": "Guardando...", "select": "Selecciona una opción...",
           "step_of": "Paso {step} de {total}", "interview_label": "Entrevista Financiera"},
}

PART_META = {
    "part1_identity": {
        "en": ("About You", "Basic info so advice matches your country and life stage."),
        "hi": ("आपके बारे में", "आपके देश और जीवन स्तर के अनुसार जानकारी।"),
        "gu": ("તમારા વિશે", "તમારા દેશ અને જીવનના તબક્કા અનુસાર સલાહ."),
        "es": ("Sobre Ti", "Información básica para adaptar los consejos."),
    },
    "part2_finances": {
        "en": ("Your Money Situation", "Only used to personalise your plan — never shared."),
        "hi": ("आपकी वित्तीय स्थिति", "केवल आपकी योजना को व्यक्तिगत बनाने के लिए।"),
        "gu": ("તમારી આર્થિક સ્થિતિ", "ફક્ત તમારી યોજના માટે — ક્યારેય શેર નહીં થાય."),
        "es": ("Tu Situación Económica", "Solo para personalizar tu plan — nunca se comparte."),
    },
    "part3_goals": {
        "en": ("What Are You Saving For?", "Your goal and timeframe shape the whole plan."),
        "hi": ("आप किसलिए बचत कर रहे हैं?", "आपका लक्ष्य और समयसीमा पूरी योजना निर्धारित करती है।"),
        "gu": ("તમે શા માટે બચત કરો છો?", "તમારો ધ્યેય અને સમય આખી યોજના ઘડે છે."),
        "es": ("¿Para Qué Estás Ahorrando?", "Tu objetivo y plazo determinan todo el plan."),
    },
    "part4_risk": {
        "en": ("How Do You Handle Risk?", "Be honest — no wrong answer. This protects you from a plan that keeps you up at night."),
        "hi": ("जोखिम के साथ आप कैसा महसूस करते हैं?", "ईमानदार रहें — कोई गलत उत्तर नहीं।"),
        "gu": ("જોખમ સાથે તમે કેવું અનુભવો છો?", "પ્રામાણિક રહો — કોઈ ખોટો જવાબ નથી."),
        "es": ("¿Cómo Manejas el Riesgo?", "Sé honesto — no hay respuesta incorrecta."),
    },
    "part5_preferences": {
        "en": ("Final Preferences", "Last step — fine-tunes which investment types show up."),
        "hi": ("अंतिम प्राथमिकताएं", "अंतिम चरण — निवेश प्रकार तय करता है।"),
        "gu": ("અંતિમ પસંદગી", "છેલ્લું પગલું — રોકાણ પ્રકાર નક્કી કરે."),
        "es": ("Preferencias Finales", "Último paso — ajusta los tipos de inversión."),
    },
}

# Each question: label per lang, and options dict (value -> label per lang)
QUESTIONS = {
    "age": {
        "en": "How old are you?",
        "hi": "आपकी उम्र कितनी है?",
        "gu": "તમારી ઉંમર કેટલી છે?",
        "es": "¿Cuántos años tienes?",
    },
    "country": {
        "en": "Which country do you live in?",
        "hi": "आप किस देश में रहते हैं?",
        "gu": "તમે કયા દેશમાં રહો છો?",
        "es": "¿En qué país vives?",
    },
    "state": {
        "en": "State / Province",
        "hi": "राज्य / प्रांत",
        "gu": "રાજ્ય / પ્રાંત",
        "es": "Estado / Provincia",
    },
    "city": {
        "en": "City",
        "hi": "शहर",
        "gu": "શહેર",
        "es": "Ciudad",
    },
    "employment_status": {
        "en": "What best describes your work situation?",
        "hi": "आपकी कार्य स्थिति को सबसे अच्छा क्या बताता है?",
        "gu": "તમારી કામની સ્થિતિ સૌથી સારી રીતે શું વર્ણવે?",
        "es": "¿Qué describe mejor tu situación laboral?",
        "options": {
            "Salaried":       {"en": "💼 I work for a company (salaried)",    "hi": "💼 कंपनी में नौकरी करता/करती हूं",         "gu": "💼 કંપનીમાં નોकरी करु छु",           "es": "💼 Trabajo para una empresa"},
            "Self-employed":  {"en": "🧑‍💻 Self-employed / freelancer",         "hi": "🧑‍💻 स्व-रोजगार / फ्रीलांसर",              "gu": "🧑‍💻 સ્વ-રોजगार / ফ্রিলান্সার",         "es": "🧑‍💻 Autónomo / freelancer"},
            "Business owner": {"en": "🏪 I own a business",                    "hi": "🏪 खुद का व्यापार है",                    "gu": "🏪 મારો ખુદनो ধंधা छे",              "es": "🏪 Tengo mi propio negocio"},
            "Student":        {"en": "📚 I am a student",                       "hi": "📚 मैं छात्र/छात्रा हूं",                 "gu": "📚 हुं विद्यार्थी छु",               "es": "📚 Soy estudiante"},
            "Retired":        {"en": "🏖️ I am retired",                         "hi": "🏖️ सेवानिवृत्त हूं",                     "gu": "🏖️ निवृत्त छु",                      "es": "🏖️ Estoy jubilado"},
            "Unemployed":     {"en": "⏸️ Not currently working",                "hi": "⏸️ अभी काम नहीं कर रहा/रही",             "gu": "⏸️ હाল काम नथी",                    "es": "⏸️ No estoy trabajando"},
        },
    },
    "monthly_income": {
        "en": "What is your monthly income? (rough estimate is fine, in your local currency)",
        "hi": "आपकी मासिक आय क्या है? (अनुमान ठीक है, अपनी मुद्रा में)",
        "gu": "તમારી માसिक आवक केटली छे? (अंदाज चाले, तमारी चलणमां)",
        "es": "¿Cuál es tu ingreso mensual? (una estimación es suficiente)",
    },
    "monthly_expenses": {
        "en": "How much do you spend per month? (rent, food, bills, transport, etc.)",
        "hi": "आप प्रति माह कितना खर्च करते हैं? (किराया, खाना, बिल आदि)",
        "gu": "દर महिने केटलो खर्च थाय? (भाडु, खाना, बिल वगेरे)",
        "es": "¿Cuánto gastas al mes? (alquiler, comida, facturas, etc.)",
    },
    "existing_savings": {
        "en": "How much do you currently have saved or available to invest right now?",
        "hi": "अभी आपके पास कितनी बचत है या निवेश के लिए कितना उपलब्ध है?",
        "gu": "हाल तमारी पासे केटली बचत छे?",
        "es": "¿Cuánto tienes ahorrado o disponible para invertir ahora?",
    },
    "existing_debt": {
        "en": "Total loans or debts you owe right now (enter 0 if you have none)",
        "hi": "आपका कुल कर्ज कितना है? (कोई नहीं है तो 0 दर्ज करें)",
        "gu": "तमारी कुल लोन / देवु केटलु छे? (न होय तो 0 लखो)",
        "es": "Total de préstamos o deudas actuales (ingresa 0 si no tienes)",
    },
    "emergency_fund_months": {
        "en": "If you lost your income tomorrow, how many months could you survive on savings alone?",
        "hi": "अगर कल आपकी आय बंद हो जाए, तो बचत से कितने महीने चला सकते हैं?",
        "gu": "जो काले आवक बंध थाय, तो बचतथी केटला महिना चलावी शको?",
        "es": "¿Cuántos meses podrías sobrevivir con tus ahorros si perdieras tus ingresos?",
        "options": {
            "0":   {"en": "Less than a month — I'd struggle right away",   "hi": "एक महीने से कम — तुरंत परेशानी होगी",    "gu": "एक महिनाथी ओछा",       "es": "Menos de un mes"},
            "1-2": {"en": "1–2 months",                                     "hi": "1–2 महीने",                              "gu": "1–2 महिना",             "es": "1–2 meses"},
            "3-5": {"en": "3–5 months — a decent buffer",                   "hi": "3–5 महीने — एक अच्छा बफर",              "gu": "3–5 महिना — सारो बफर", "es": "3–5 meses — un buen colchón"},
            "6+":  {"en": "6+ months — I'm well covered",                   "hi": "6+ महीने — अच्छी सुरक्षा है",           "gu": "6+ महिना — सारी सुरक्षा", "es": "6+ meses — bien cubierto"},
        },
    },
    "primary_goal": {
        "en": "What is the main reason you want to invest?",
        "hi": "आप मुख्य रूप से किस लिए निवेश करना चाहते हैं?",
        "gu": "तमे मुख्यत्वे शा माटे रोकाण करवा माँगो छो?",
        "es": "¿Cuál es la razón principal por la que quieres invertir?",
        "options": {
            "Retirement":           {"en": "🏖️ Retirement — financial freedom when I stop working",     "hi": "🏖️ सेवानिवृत्ति",            "gu": "🏖️ निवृत्ति",         "es": "🏖️ Jubilación"},
            "Wealth growth":        {"en": "📈 Grow my wealth over time",                               "hi": "📈 संपत्ति बढ़ाना",           "gu": "📈 संपत्ति वधारवी",   "es": "📈 Hacer crecer mi patrimonio"},
            "Buying a home":        {"en": "🏠 Buy a home",                                             "hi": "🏠 घर खरीदना",               "gu": "🏠 घर खरीदवु",        "es": "🏠 Comprar una casa"},
            "Children's education": {"en": "🎓 Fund my children's education",                          "hi": "🎓 बच्चों की शिक्षा",         "gu": "🎓 बाळकोनु शिक्षण",  "es": "🎓 Educación de mis hijos"},
            "Short-term savings goal": {"en": "🎯 A specific goal in 1–3 years (travel, car, wedding)", "hi": "🎯 1–3 साल में लक्ष्य",      "gu": "🎯 1–3 वर्षमा लक्ष्य", "es": "🎯 Objetivo en 1–3 años"},
            "Passive income":       {"en": "💰 Earn passive income (dividends, interest, rent)",        "hi": "💰 निष्क्रिय आय कमाना",      "gu": "💰 निष्क्रिय आवक",   "es": "💰 Ingresos pasivos"},
        },
    },
    "investment_horizon_years": {
        "en": "How many years before you'll need this money?",
        "hi": "आपको इस पैसे की कितने साल बाद जरूरत होगी?",
        "gu": "तमने आ पैसाडी जरूर केटला वर्षे पडशे?",
        "es": "¿Cuántos años faltan para necesitar este dinero?",
    },
    "target_amount": {
        "en": "Is there a specific amount you are aiming for? (Enter 0 if not sure)",
        "hi": "क्या आप एक निश्चित राशि तक पहुंचना चाहते हैं? (नहीं पता तो 0 दर्ज करें)",
        "gu": "शुं तमे कोई चोक्कस रकम सुधी पहोंचवा माँगो छो? (न खबर होय तो 0)",
        "es": "¿Tienes un monto específico como meta? (Ingresa 0 si no estás seguro)",
    },
    "monthly_investment_capacity": {
        "en": "How much can you set aside for investing each month?",
        "hi": "आप हर महीने निवेश के लिए कितना अलग रख सकते हैं?",
        "gu": "दर महिने रोकाण माटे केटली रकम बाजु पर राखी शको?",
        "es": "¿Cuánto puedes reservar para invertir cada mes?",
    },
    "risk_reaction": {
        "en": "Imagine you invested ₹1,00,000 and after one month it dropped to ₹80,000 (a 20% loss). What would you do?",
        "hi": "मान लीजिए आपने ₹1,00,000 का निवेश किया और एक महीने में यह ₹80,000 हो गया। आप क्या करेंगे?",
        "gu": "कल्पना करो के तमे ₹1,00,000 नु रोकाण कर्यु अने एक महिनामां ₹80,000 थयु. शुं करशो?",
        "es": "Imagina que invertiste ₹1,00,000 y en un mes bajó a ₹80,000 (20% de pérdida). ¿Qué harías?",
        "options": {
            "Sell everything immediately":         {"en": "😰 Sell everything — I cannot take this loss",          "hi": "😰 सब बेच दूंगा — यह नुकसान नहीं सहूंगा",  "gu": "😰 बधु वेची दउ",         "es": "😰 Vendo todo — no tolero esta pérdida"},
            "Sell some to limit losses":           {"en": "😟 Sell some to reduce losses",                         "hi": "😟 कुछ बेचूंगा — नुकसान घटाने के लिए",     "gu": "😟 थोडुक वेची दउ",       "es": "😟 Vendo algo para reducir pérdidas"},
            "Do nothing and wait":                 {"en": "😐 Do nothing — markets recover, I'll wait it out",     "hi": "😐 कुछ नहीं — बाजार ठीक हो जाएगा",        "gu": "😐 राह जोउ — बजार सुधरशे", "es": "😐 No hago nada — los mercados se recuperan"},
            "Invest more while prices are low":    {"en": "😊 Buy more! Lower prices = better opportunity for me", "hi": "😊 और खरीदूंगा! सस्ते दाम में मौका है",    "gu": "😊 वधारे खरीदु! ससता भावमां",  "es": "😊 ¡Compro más! Precios bajos = gran oportunidad"},
        },
    },
    "investment_experience": {
        "en": "How would you describe your investing experience so far?",
        "hi": "अब तक आपका निवेश अनुभव कैसा रहा है?",
        "gu": "अत्यार सुधी तमारो रोकाण अनुभव केवो छे?",
        "es": "¿Cómo describirías tu experiencia en inversiones hasta ahora?",
        "options": {
            "Complete beginner": {"en": "🌱 Never invested — total beginner",           "hi": "🌱 कभी निवेश नहीं किया",       "gu": "🌱 ક્યारेय रोकाण नथी कर्यु",  "es": "🌱 Nunca he invertido — principiante total"},
            "Some experience":   {"en": "📚 Know the basics, tried a little",           "hi": "📚 थोड़ी जानकारी और अनुभव है",  "gu": "📚 थोडो अनुभव छे",           "es": "📚 Conozco lo básico, algo de experiencia"},
            "Experienced":       {"en": "💼 Invest regularly and follow the market",     "hi": "💼 नियमित निवेश करता/करती हूं", "gu": "💼 नियमित रोकाण करु छु",      "es": "💼 Invierto regularmente y sigo el mercado"},
            "Expert":            {"en": "🏆 Follow markets closely, advanced knowledge", "hi": "🏆 बाजारों पर गहरी नजर रखता हूं", "gu": "🏆 बजारो पर गहेरी नजर राखु", "es": "🏆 Sigo los mercados de cerca, conocimiento avanzado"},
        },
    },
    "risk_preference": {
        "en": "Which statement feels most like you?",
        "hi": "इनमें से कौन सा कथन आप पर सबसे अधिक लागू होता है?",
        "gu": "कई वात तमने सौथी वधारे लागु पडे?",
        "es": "¿Cuál afirmación te describe mejor?",
        "options": {
            "I prefer guaranteed, stable returns even if they are low":                                  {"en": "🛡️ I prefer safety — stable but lower returns are fine by me",     "hi": "🛡️ सुरक्षा पसंद है — कम लेकिन गारंटीड रिटर्न",      "gu": "🛡️ सुरक्षा पसंद छे",   "es": "🛡️ Prefiero seguridad — retornos estables aunque menores"},
            "I prefer a mix of stability and growth":                                                    {"en": "⚖️ A balance — some safety, some growth potential",                "hi": "⚖️ संतुलन — सुरक्षा और विकास दोनों",                "gu": "⚖️ संतुलन — सुरक्षा अने वृद्धि",  "es": "⚖️ Un equilibrio — algo de seguridad y algo de crecimiento"},
            "I am comfortable with significant ups and downs for higher long-term growth":               {"en": "🚀 I can handle big swings for bigger long-term gains",             "hi": "🚀 उतार-चढ़ाव सह सकता हूं — बड़े लाभ के लिए",        "gu": "🚀 मोटा उतार-चढाव सहन करी शकु",  "es": "🚀 Puedo con grandes variaciones por mayores ganancias"},
        },
    },
    "income_stability": {
        "en": "How reliable / predictable is your monthly income?",
        "hi": "आपकी मासिक आय कितनी नियमित और अनुमानित है?",
        "gu": "तमारी मासिक आवक केटली नियमित छे?",
        "es": "¿Qué tan predecible es tu ingreso mensual?",
        "options": {
            "Very stable":         {"en": "✅ Very stable — same amount every month",      "hi": "✅ बहुत स्थिर — हर महीने एक जैसी",   "gu": "✅ खूब स्थिर",           "es": "✅ Muy estable — el mismo monto cada mes"},
            "Somewhat stable":     {"en": "〰️ Mostly stable — small changes sometimes",   "hi": "〰️ ज्यादातर स्थिर — कभी-कभी बदलाव", "gu": "〰️ थोडी-घणी स्थिर",     "es": "〰️ Mayormente estable — pequeñas variaciones"},
            "Unstable / variable": {"en": "📊 Varies a lot — commissions, gigs, seasons", "hi": "📊 बहुत उतार-चढ़ाव — महीने-महीने",   "gu": "📊 ઘણो बदलाव महिने-महिने", "es": "📊 Varía mucho — comisiones, temporadas"},
        },
    },
    "interested_assets": {
        "en": "Which types of investments sound interesting to you? (Pick all that apply — it's okay to select everything if you're not sure)",
        "hi": "आपको कौन से निवेश प्रकार रुचिकर लगते हैं? (सभी चुन सकते हैं यदि निश्चित नहीं)",
        "gu": "कई रोकाण प्रकार तमने रसप्रद लागे? (बधा चूंटी शको जो खबर न होय)",
        "es": "¿Qué tipos de inversiones te interesan? (Puedes seleccionar todos si no estás seguro)",
    },
    "ethical_investing": {
        "en": "Would you like to avoid companies involved in tobacco, gambling, weapons, or fossil fuels? (This is called ethical / ESG investing)",
        "hi": "क्या आप तंबाकू, जुआ, हथियार या जीवाश्म ईंधन कंपनियों में निवेश से बचना चाहते हैं? (इसे ESG निवेश कहते हैं)",
        "gu": "शुं तमे तमाकु, जुगार, हथियार या fossil fuel कंपनियोमां रोकाण टाळवा माँगो? (आने ESG रोकाण कहे छे)",
        "es": "¿Te gustaría evitar empresas de tabaco, juego, armas o combustibles fósiles? (Se llama inversión ESG)",
        "options": {
            "Yes":           {"en": "Yes — please consider ethical investments", "hi": "हाँ — नैतिक निवेश पर विचार करें", "gu": "हा — नैतिक रोकाण",     "es": "Sí — considera inversiones éticas"},
            "No":            {"en": "No — just optimise for returns",             "hi": "नहीं — केवल रिटर्न के लिए",       "gu": "ना — ফक्त रिटर्न",     "es": "No — solo optimiza para rendimientos"},
            "No preference": {"en": "No strong preference",                       "hi": "कोई खास प्राथमिकता नहीं",         "gu": "कोई खास पसंद नहीं",    "es": "Sin preferencia particular"},
        },
    },
    "liquidity_need": {
        "en": "How quickly might you need access to this money in an emergency?",
        "hi": "आपातकाल में आपको इस पैसे की कितनी जल्दी जरूरत पड़ सकती है?",
        "gu": "इमरजेंसीमां आ पैसा केटली जल्दी जोइए?",
        "es": "¿Qué tan rápido podrías necesitar acceder a este dinero en una emergencia?",
        "options": {
            "Very important":     {"en": "🚨 Could need it any time — keep it accessible",      "hi": "🚨 कभी भी जरूरत हो सकती है",         "gu": "🚨 गमे त्यारे जोइए",         "es": "🚨 Podría necesitarlo en cualquier momento"},
            "Somewhat important": {"en": "⏳ Might need it within a year or two",               "hi": "⏳ एक-दो साल में जरूरत पड़ सकती है",  "gu": "⏳ एक-बे वर्षमां जोइए",      "es": "⏳ Podría necesitarlo en un año o dos"},
            "Not important":      {"en": "🔒 Long-term — won't touch it for many years",        "hi": "🔒 दीर्घकालिक — सालों तक नहीं छूऊंगा", "gu": "🔒 लांबा गाळा माटे — वर्षो सुधी नहीं",  "es": "🔒 A largo plazo — no lo tocaré por años"},
        },
    },
}


def get_label(question_id, lang="en"):
    q = QUESTIONS.get(question_id, {})
    return q.get(lang) or q.get("en") or question_id


def get_option_label(question_id, option_value, lang="en"):
    opts = QUESTIONS.get(question_id, {}).get("options", {})
    opt = opts.get(option_value, {})
    if isinstance(opt, dict):
        return opt.get(lang) or opt.get("en") or option_value
    return option_value


def get_part_meta(part_key, lang="en"):
    meta = PART_META.get(part_key, {})
    t = meta.get(lang) or meta.get("en") or ("", "")
    return t[0], t[1]


def get_ui(key, lang="en", **kwargs):
    ui_block = UI.get(lang) or UI["en"]
    text = ui_block.get(key, key)
    return text.format(**kwargs) if kwargs else text
