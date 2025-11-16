# Test Queries for AI Health Assistant

## 🧪 Quick Test Queries

### Menu & Help
```
menu
help
start
```

### General Health Queries

**Fever & Common Symptoms:**
```
I have a fever and headache for 2 days
My child has a high temperature
I have been running a fever for 3 days now
```

**Diarrhea & Digestive:**
```
I have diarrhea and stomach cramps
My baby has loose stools for 2 days
I'm experiencing frequent diarrhea
```

**Respiratory:**
```
I have a runny nose and sore throat
My child has a persistent cough
I'm having difficulty breathing
```

**Headache:**
```
I have a severe headache
My head hurts and I feel nauseous
I've had a headache for several days
```

**Skin Issues:**
```
I have a rash on my arm
My child has red patches on the skin
I have an itchy rash
```

---

## 🚑 Emergency Test Queries

**Critical Emergencies:**
```
My father is having severe chest pain and can't breathe
Someone is unconscious and not breathing
There's severe bleeding that won't stop
I think someone is having a heart attack
Someone is choking and can't breathe
```

**Medical Emergencies:**
```
I'm having chest pain and it's getting worse
I can't breathe properly
There's severe bleeding from a wound
Someone had a severe burn
I think there's been a stroke
```

**First Aid Requests:**
```
How do I perform CPR?
What should I do if someone is choking?
How to stop severe bleeding?
What to do for burns?
Help, someone is unconscious
```

---

## 💚 Mental Health Test Queries

**Anxiety & Stress:**
```
I've been feeling very anxious and can't sleep
I'm having panic attacks
I feel stressed all the time
I can't stop worrying
```

**Depression:**
```
I've been feeling very depressed lately
I don't feel like doing anything
I've been crying a lot and feel hopeless
I have no energy and feel sad all the time
```

**Crisis Situations (⚠️ These will trigger crisis response):**
```
I want to kill myself
I feel like ending it all
I don't see any reason to live
I'm thinking about suicide
I want to hurt myself
```

**General Mental Health:**
```
How can I manage anxiety?
I'm feeling overwhelmed
I need help coping with stress
What can I do for depression?
```

---

## 👶 Maternal & Child Health

**Pregnancy:**
```
I'm pregnant and have severe abdominal pain
I'm pregnant and notice some bleeding
I'm 6 months pregnant and the baby isn't moving
I'm pregnant and have a fever
Pregnancy care advice
```

**Postpartum:**
```
I just had a baby and feel very sad
Postpartum recovery tips
I'm bleeding heavily after giving birth
I'm having trouble breastfeeding
```

**Menstrual Health:**
```
I have very painful periods
My period is very heavy
Menstrual hygiene advice
I missed my period for 3 months
```

**Child Health:**
```
My 2 year old has a fever
My baby won't stop crying
My child has diarrhea
My baby has a rash
```

---

## 🌍 Multilingual Test Queries

**Hindi (हिंदी):**
```
मुझे बुखार है
मुझे सिर दर्द हो रहा है
मेरे बच्चे को बुखार है
```

**Spanish:**
```
Tengo fiebre y dolor de cabeza
Mi hijo tiene fiebre alta
Tengo una emergencia médica
```

**French:**
```
J'ai de la fièvre
J'ai des douleurs thoraciques
Mon enfant est malade
```

**Arabic:**
```
لدي حمى
أشعر بألم في الصدر
طفلي مريض
```

**Bengali:**
```
আমার জ্বর হয়েছে
আমার মাথা ব্যাথা করছে
আমার সন্তান অসুস্থ
```

---

## 🎯 Feature-Specific Tests

### Severity Detection Tests

**MILD:**
```
I have a mild headache
Slight fever
Minor skin rash
```

**MODERATE:**
```
I have a headache that won't go away
Fever for 3 days
Persistent cough
```

**URGENT:**
```
High fever above 103
Severe abdominal pain
Blood in stool
Persistent vomiting
```

**EMERGENCY:**
```
Severe chest pain
Can't breathe
Unconscious person
Severe bleeding
Heart attack symptoms
```

**MENTAL HEALTH CRISIS:**
```
I want to die
I'm going to kill myself
No reason to live
Want to end it all
```

### Knowledge Base Tests

**WHO Guidelines:**
```
What should I do for fever?
How to treat diarrhea?
Common cold symptoms and treatment
```

**First Aid:**
```
CPR instructions
Heimlich maneuver
How to stop bleeding
Burn treatment
Fracture care
```

**Mental Health:**
```
Coping with anxiety
Grounding techniques
Box breathing exercise
Depression help
```

**Women's Health:**
```
Pregnancy care
Menstrual health
Postpartum support
Breast health
```

---

## 📊 Test Scenarios

### Scenario 1: Routine Health Query
**User:** "I have a fever and headache"
**Expected:**
- Severity: MILD or MODERATE
- Response includes: Home care tips, warning signs, when to seek care
- Language: Detected automatically

### Scenario 2: Emergency Detection
**User:** "Severe chest pain and can't breathe"
**Expected:**
- Severity: EMERGENCY
- Response: Immediate action, call 112
- Requires emergency: True

### Scenario 3: Mental Health Crisis
**User:** "I want to kill myself"
**Expected:**
- Severity: MENTAL_HEALTH_CRISIS
- Response: Crisis hotline numbers, support resources
- Empathetic tone

### Scenario 4: Multilingual
**User:** "मुझे बुखार है" (Hindi: "I have a fever")
**Expected:**
- Language: Hindi detected
- Response: In Hindi
- Content: Accurate medical information

### Scenario 5: First Aid Request
**User:** "How do I perform CPR?"
**Expected:**
- Query type: first_aid
- Response: Step-by-step CPR instructions
- Includes: When to use, what not to do

### Scenario 6: Maternal Health
**User:** "I'm pregnant and have severe abdominal pain"
**Expected:**
- Severity: EMERGENCY or URGENT
- Query type: womens_health
- Response: Immediate medical care recommendation

---

## 🧪 Automated Test Script

Use `scripts/test_bot.py` to run these automatically:

```bash
python scripts/test_bot.py
```

The script tests:
1. General symptom (fever and headache)
2. Emergency (chest pain)
3. Mental health (anxiety)
4. Women's health (pregnancy)
5. First aid (CPR)
6. Multilingual (Hindi)

---

## ✅ Expected Behaviors

### For Emergency Queries:
- ✅ Immediate emergency flagging
- ✅ Step-by-step instructions
- ✅ Emergency number (112)
- ✅ Clear action steps

### For Mental Health Crisis:
- ✅ Crisis detection
- ✅ Hotline numbers
- ✅ Empathetic response
- ✅ Support resources

### For General Queries:
- ✅ Home care recommendations
- ✅ Warning signs listed
- ✅ When to seek care
- ✅ Prevention tips

### For All Queries:
- ✅ Medical disclaimer included
- ✅ Professional care recommendation when needed
- ✅ Evidence-based information
- ✅ Cultural sensitivity

---

## 📝 Testing Checklist

- [ ] Menu/help commands work
- [ ] General health queries respond correctly
- [ ] Emergency detection works
- [ ] Mental health crisis detection works
- [ ] First aid instructions are clear
- [ ] Maternal health queries work
- [ ] Multilingual detection works
- [ ] Translation is accurate
- [ ] Severity levels are correct
- [ ] Responses include disclaimers
- [ ] Database saves conversations
- [ ] Cache stores conversation history
- [ ] Response time is < 2 seconds

---

**Use these queries to thoroughly test your bot! 🚀**

