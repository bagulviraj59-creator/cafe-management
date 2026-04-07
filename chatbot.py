"""
Rule-based AI Chatbot for Café Recommendations
Understands mood, taste, budget, and dietary preferences
"""

import random

# Keyword mappings
MOOD_MAP = {
    'tired': ['caffeine', 'energy', 'strong'],
    'stressed': ['stress-relief', 'calm', 'light'],
    'happy': ['sweet', 'fruity', 'happy'],
    'sad': ['sweet', 'chocolate', 'dessert', 'comfort'],
    'hot': ['cold', 'refreshing', 'summer'],
    'cold': ['hot', 'warm', 'spicy'],
    'bored': ['snack', 'crispy', 'savory'],
    'hungry': ['filling', 'lunch', 'breakfast'],
    'celebrating': ['sweet', 'dessert', 'fruity', 'happy'],
    'romantic': ['creamy', 'chocolate', 'smooth'],
    'working': ['caffeine', 'energy', 'strong'],
    'studying': ['caffeine', 'energy'],
}

TASTE_MAP = {
    'sweet': ['sweet', 'dessert', 'chocolate', 'fruity'],
    'spicy': ['spicy', 'hot'],
    'salty': ['savory', 'salty', 'crispy'],
    'bitter': ['strong', 'caffeine'],
    'sour': ['fruity', 'refreshing'],
    'creamy': ['creamy', 'milk', 'smooth'],
    'light': ['low-calorie', 'healthy', 'light'],
    'heavy': ['filling', 'lunch'],
}

DIET_MAP = {
    'vegan': ['vegan', 'healthy'],
    'low calorie': ['low-calorie', 'healthy', 'light'],
    'diet': ['low-calorie', 'healthy'],
    'healthy': ['healthy', 'low-calorie', 'light'],
    'indulge': ['sweet', 'creamy', 'chocolate', 'filling'],
}

GREETINGS = [
    "Hi there! ☕ Welcome to Brew & Bliss Café! I'm your virtual barista. Ask me for recommendations based on your mood, taste, or budget!",
    "Hello! 🌟 I'm your AI café assistant. Tell me how you're feeling or what you're craving and I'll suggest the perfect item for you!",
    "Hey! Great to see you at Brew & Bliss! 😊 What are you in the mood for today? Tell me your vibe and I'll find something amazing!"
]

BUDGET_KEYWORDS = ['cheap', 'budget', 'affordable', 'less than', 'under', 'low price', 'inexpensive']
EXPENSIVE_KEYWORDS = ['best', 'premium', 'special', 'luxury', 'expensive', 'top']

def extract_budget(message):
    """Extract budget from message if mentioned"""
    import re
    # Match patterns like "under 100", "less than 150", "budget 80"
    patterns = [
        r'under (\d+)',
        r'less than (\d+)',
        r'below (\d+)',
        r'budget (\d+)',
        r'within (\d+)',
        r'(\d+) rupees',
        r'rs\.?\s*(\d+)',
    ]
    for pattern in patterns:
        match = re.search(pattern, message.lower())
        if match:
            return int(match.group(1))
    return None

def find_matching_items(tags_wanted, items, budget=None, max_results=3):
    """Score and rank menu items by tag overlap"""
    scored = []
    for item in items:
        item_tags = [t.strip().lower() for t in (item.get('tags') or '').split(',')]
        score = sum(1 for tag in tags_wanted if tag in item_tags)
        if score > 0:
            if budget and item['price'] > budget:
                continue
            scored.append((score, item))
    
    scored.sort(key=lambda x: -x[0])
    return [item for _, item in scored[:max_results]]

def format_recommendation(items, intro="Here's what I'd recommend:"):
    if not items:
        return None
    response = intro + "\n\n"
    for item in items:
        emoji = get_category_emoji(item.get('category', ''))
        response += f"{emoji} **{item['name']}** — ₹{item['price']}\n"
    return response

def get_category_emoji(category):
    emojis = {
        'Coffee': '☕', 'Tea': '🍵', 'Cold Drinks': '🥤',
        'Snacks': '🍟', 'Desserts': '🍰', 'Breakfast': '🥞'
    }
    return emojis.get(category, '🍽️')

def get_recommendation(message, items):
    """Main chatbot function - returns a response string"""
    msg = message.lower().strip()
    
    # --- Greeting ---
    if any(w in msg for w in ['hi', 'hello', 'hey', 'hola', 'greetings', 'good morning', 'good evening']):
        return random.choice(GREETINGS)
    
    # --- Help ---
    if any(w in msg for w in ['help', 'what can you do', 'how does this work']):
        return ("I can help you find the perfect café item! 🎯\n\n"
                "Try asking me:\n"
                "• 'I feel tired' → energy boost suggestions\n"
                "• 'Something sweet under ₹100' → budget-friendly sweets\n"
                "• 'Low calorie drink' → healthy options\n"
                "• 'I'm hungry' → filling meals\n"
                "• 'Something cold' → refreshing drinks\n\n"
                "What are you craving today? 😊")
    
    # --- Thank you ---
    if any(w in msg for w in ['thank', 'thanks', 'great', 'perfect', 'awesome']):
        return "You're welcome! 😊 Enjoy your order at Brew & Bliss! Don't forget to try our daily specials. Is there anything else I can help you with? ☕"
    
    # --- Collect wanted tags ---
    wanted_tags = []
    
    # Check mood
    for mood_word, tags in MOOD_MAP.items():
        if mood_word in msg:
            wanted_tags.extend(tags)
    
    # Check taste preferences
    for taste_word, tags in TASTE_MAP.items():
        if taste_word in msg:
            wanted_tags.extend(tags)
    
    # Check dietary preferences
    for diet_word, tags in DIET_MAP.items():
        if diet_word in msg:
            wanted_tags.extend(tags)
    
    # Direct category requests
    if 'coffee' in msg:
        category_items = [i for i in items if i['category'] == 'Coffee']
        budget = extract_budget(msg)
        if budget:
            category_items = [i for i in category_items if i['price'] <= budget]
        if category_items:
            picks = random.sample(category_items, min(3, len(category_items)))
            return format_recommendation(picks, "Great choice! Here are our coffee options: ☕")
    
    if 'tea' in msg:
        category_items = [i for i in items if i['category'] == 'Tea']
        if category_items:
            picks = random.sample(category_items, min(3, len(category_items)))
            return format_recommendation(picks, "We have some wonderful teas! 🍵")
    
    if any(w in msg for w in ['dessert', 'sweet dish', 'something sweet']):
        wanted_tags.extend(['sweet', 'dessert', 'chocolate'])
    
    if any(w in msg for w in ['drink', 'beverage', 'something to drink']):
        wanted_tags.extend(['cold', 'refreshing', 'summer'])
    
    if any(w in msg for w in ['eat', 'food', 'snack', 'munch']):
        wanted_tags.extend(['savory', 'filling', 'snack'])
    
    # Extract budget
    budget = extract_budget(msg)
    
    # Cheap/budget keywords
    if any(w in msg for w in BUDGET_KEYWORDS):
        budget = budget or 100
        if not wanted_tags:
            affordable = [i for i in items if i['price'] <= budget]
            if affordable:
                picks = random.sample(affordable, min(3, len(affordable)))
                return format_recommendation(picks, f"Here are some great options under ₹{budget}: 💰")
    
    # --- Find matches ---
    if wanted_tags:
        matched = find_matching_items(list(set(wanted_tags)), items, budget)
        if matched:
            intros = [
                "Based on what you said, I think you'll love these: 😊",
                "Perfect picks for you! 🎯",
                "Here's what I'd recommend for your mood: ✨",
                "These would be just right for you! ☕"
            ]
            response = format_recommendation(matched, random.choice(intros))
            if budget:
                response += f"\n_All options are within your ₹{budget} budget!_"
            return response
    
    # --- Fallback: suggest featured items ---
    featured = [i for i in items if i.get('category') in ['Coffee', 'Cold Drinks', 'Desserts']]
    if featured:
        picks = random.sample(featured, min(3, len(featured)))
        return (format_recommendation(picks, "I'm not sure what you're looking for, but here are some of our popular picks! 🌟") +
                "\n\nTip: Tell me your mood (tired/happy/stressed) or what you're craving (sweet/spicy/cold) for better suggestions!")
    
    return ("I'm still learning! 😊 Try asking me:\n"
            "• 'Suggest something sweet'\n"
            "• 'I want a cold drink under ₹100'\n"
            "• 'I feel tired, what should I have?'\n"
            "• 'Something healthy please'\n\n"
            "I'll find the perfect café item for you! ☕")
