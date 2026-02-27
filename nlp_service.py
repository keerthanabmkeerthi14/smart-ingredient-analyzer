import spacy
import re
from typing import List, Dict

# Load spaCy model
nlp = spacy.load("en_core_web_sm")

class IngredientAnalyzer:
    def __init__(self):
        self.category_keywords = {
            "Preservatives": ["benzoate", "sorbate", "propionate", "nitrite", "nitrate", "sulfite"],
            "Emulsifiers": ["lecithin", "polysorbate", "mono", "diglyceride", "glyceride"],
            "Thickeners": ["gum", "starch", "cellulose", "xanthan", "guar", "carrageenan"],
            "Flavor Enhancers": ["glutamate", "msg", "citric acid", "inosinate", "guanylate"],
            "Color Additives": ["carotene", "tartrazine", "caramel", "annatto", "carmine"],
            "Antioxidants": ["ascorbic", "tocopherol", "vitamin c", "vitamin e", "bha", "bht"],
            "Sweeteners": ["aspartame", "sucralose", "saccharin", "stevia", "xylitol"],
            "Stabilizers": ["agar", "pectin", "gelatin", "carrageenan"]
        }
        
        self.role_descriptions = {
            "Preservatives": "Prevents spoilage and extends shelf life",
            "Emulsifiers": "Helps blend ingredients that don't naturally mix",
            "Thickeners": "Adds thickness and improves texture",
            "Flavor Enhancers": "Intensifies and improves taste",
            "Color Additives": "Provides or maintains color",
            "Antioxidants": "Prevents oxidation and maintains freshness",
            "Sweeteners": "Provides sweetness with fewer calories",
            "Stabilizers": "Maintains consistency and prevents separation"
        }

    def extract_ingredients(self, text: str) -> List[str]:
        """Extract ingredient names from text"""
        text = text.replace('\n', ', ')
        ingredients = re.split(r'[,;]', text)
        cleaned = []
        for ingredient in ingredients:
            clean = re.sub(r'\([^)]*\)', '', ingredient)
            clean = re.sub(r'\d+%?', '', clean)
            clean = clean.strip()
            if clean and len(clean) > 2:
                cleaned.append(clean)
        return cleaned

    def classify_ingredient(self, ingredient_name: str) -> Dict[str, str]:
        """Classify ingredient and suggest category and role"""
        ingredient_lower = ingredient_name.lower()
        matched_category = "Other"
        matched_role = "General food ingredient"
        
        for category, keywords in self.category_keywords.items():
            for keyword in keywords:
                if keyword in ingredient_lower:
                    matched_category = category
                    matched_role = self.role_descriptions.get(category, "Food additive")
                    break
            if matched_category != "Other":
                break
        
        return {
            "category": matched_category,
            "functional_role": matched_role
        }

    def generate_description(self, ingredient_name: str, category: str) -> str:
        """Generate a description for the ingredient"""
        base_descriptions = {
            "Preservatives": f"{ingredient_name} is a preservative used to prevent microbial growth and extend the shelf life of food products.",
            "Emulsifiers": f"{ingredient_name} is an emulsifier that helps combine ingredients that would normally separate, such as oil and water.",
            "Thickeners": f"{ingredient_name} is a thickening agent that improves the texture and consistency of food products.",
            "Flavor Enhancers": f"{ingredient_name} is a flavor enhancer that intensifies and improves the taste profile of foods.",
            "Color Additives": f"{ingredient_name} is a color additive used to enhance or maintain the visual appeal of food products.",
            "Antioxidants": f"{ingredient_name} is an antioxidant that prevents oxidation and helps maintain freshness and quality.",
            "Sweeteners": f"{ingredient_name} is a sweetening agent that provides sweetness while potentially reducing caloric content.",
            "Stabilizers": f"{ingredient_name} is a stabilizer that maintains product consistency and prevents ingredient separation.",
            "Other": f"{ingredient_name} is a food ingredient commonly used in various food products."
        }
        return base_descriptions.get(category, base_descriptions["Other"])

    def analyze_bulk_text(self, text: str) -> List[Dict]:
        """Analyze a bulk text of ingredients and return structured data"""
        ingredients = self.extract_ingredients(text)
        results = []
        for ingredient in ingredients:
            classification = self.classify_ingredient(ingredient)
            description = self.generate_description(ingredient, classification["category"])
            results.append({
                "name": ingredient,
                "category": classification["category"],
                "functional_role": classification["functional_role"],
                "description": description
            })
        return results

    def get_simple_explanation(self, ingredient_name: str, category: str) -> dict:
        """Generate consumer-friendly explanation with health context"""
        
        simple_explanations = {
            "Preservatives": {
                "purpose": "Keeps food fresh longer and prevents it from spoiling",
                "found_in": "Bread, packaged snacks, canned foods, sodas",
                "safety": "Generally safe in small amounts. Used in very tiny quantities.",
                "tip": "Look for natural preservatives like salt or vinegar when possible."
            },
            "Emulsifiers": {
                "purpose": "Helps mix ingredients that normally don't blend (like oil and water)",
                "found_in": "Ice cream, mayonnaise, chocolate, salad dressings",
                "safety": "Common and usually safe. Found in many everyday foods.",
                "tip": "Natural emulsifiers include egg yolk and mustard."
            },
            "Thickeners": {
                "purpose": "Makes food thicker and creamier",
                "found_in": "Yogurt, sauces, soups, puddings",
                "safety": "Usually derived from natural sources and considered safe.",
                "tip": "Many are actually beneficial fibers that help digestion."
            },
            "Flavor Enhancers": {
                "purpose": "Makes food taste better and more flavorful",
                "found_in": "Chips, instant noodles, frozen meals, soups",
                "safety": "Safe for most people, but some may be sensitive to them.",
                "tip": "Natural alternatives include herbs, spices, and citrus."
            },
            "Color Additives": {
                "purpose": "Makes food look more appealing and appetizing",
                "found_in": "Candies, beverages, baked goods, cereals",
                "safety": "Tested for safety, but natural colors are preferred.",
                "tip": "Look for colors from vegetables and fruits when possible."
            },
            "Antioxidants": {
                "purpose": "Prevents food from going bad and keeps it fresh",
                "found_in": "Oils, cereals, snack foods, packaged goods",
                "safety": "Many are vitamins (like Vitamin C and E) - actually good for you!",
                "tip": "These can help preserve the nutrients in your food."
            },
            "Sweeteners": {
                "purpose": "Adds sweetness without all the sugar calories",
                "found_in": "Diet sodas, sugar-free gum, light yogurt, protein bars",
                "safety": "Approved as safe, but moderation is key with any sweetener.",
                "tip": "Natural options include stevia and monk fruit extract."
            },
            "Stabilizers": {
                "purpose": "Keeps food texture consistent and prevents separation",
                "found_in": "Ice cream, whipped cream, salad dressings, jams",
                "safety": "Usually from natural sources like seaweed or plants. Generally safe.",
                "tip": "These help your food maintain its quality over time."
            },
            "Other": {
                "purpose": "Serves various functions in food preparation",
                "found_in": "Many different food products",
                "safety": "Check specific ingredient for detailed safety information.",
                "tip": "When in doubt, choose foods with fewer additives."
            }
        }
        
        explanation = simple_explanations.get(category, simple_explanations["Other"])
        
        return {
            "ingredient": ingredient_name,
            "category": category,
            "simple_purpose": explanation["purpose"],
            "commonly_found_in": explanation["found_in"],
            "safety_info": explanation["safety"],
            "consumer_tip": explanation["tip"]
        }

# Initialize analyzer
analyzer = IngredientAnalyzer()