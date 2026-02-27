from models.database import SessionLocal
from models.ingredient import Ingredient

def add_sample_data():
    db = SessionLocal()
    
    sample_ingredients = [
        {
            "name": "Monosodium Glutamate (MSG)",
            "functional_role": "Flavor Enhancer",
            "description": "Enhances umami flavor in foods. Commonly used in Asian cuisine, soups, and processed snacks.",
            "category": "Flavor Enhancers"
        },
        {
            "name": "Xanthan Gum",
            "functional_role": "Thickener",
            "description": "A polysaccharide used as a thickening agent and stabilizer in sauces, dressings, and gluten-free products.",
            "category": "Thickeners"
        },
        {
            "name": "Carrageenan",
            "functional_role": "Stabilizer",
            "description": "Extracted from seaweed, used to stabilize and thicken dairy products, plant-based milks, and desserts.",
            "category": "Stabilizers"
        },
        {
            "name": "Ascorbic Acid",
            "functional_role": "Antioxidant",
            "description": "Also known as Vitamin C, prevents oxidation and browning in fruits, vegetables, and beverages.",
            "category": "Antioxidants"
        },
        {
            "name": "Potassium Sorbate",
            "functional_role": "Preservative",
            "description": "Prevents mold and yeast growth in cheese, wine, dried meats, and baked goods.",
            "category": "Preservatives"
        },
        {
            "name": "Guar Gum",
            "functional_role": "Thickener",
            "description": "A natural thickening agent derived from guar beans, used in ice cream, sauces, and baked goods.",
            "category": "Thickeners"
        },
        {
            "name": "Calcium Propionate",
            "functional_role": "Preservative",
            "description": "Inhibits mold growth in bread and baked goods, extending shelf life.",
            "category": "Preservatives"
        },
        {
            "name": "Polysorbate 80",
            "functional_role": "Emulsifier",
            "description": "Helps blend ingredients that don't naturally mix, used in ice cream, sauces, and cosmetics.",
            "category": "Emulsifiers"
        },
        {
            "name": "Sodium Nitrite",
            "functional_role": "Preservative",
            "description": "Preserves color and prevents bacterial growth in cured meats like bacon, ham, and hot dogs.",
            "category": "Preservatives"
        },
        {
            "name": "Beta Carotene",
            "functional_role": "Color Additive",
            "description": "Natural orange pigment used to color margarine, cheese, and beverages. Also a precursor to Vitamin A.",
            "category": "Color Additives"
        }
    ]
    
    try:
        for ingredient_data in sample_ingredients:
            # Check if ingredient already exists
            existing = db.query(Ingredient).filter(Ingredient.name == ingredient_data["name"]).first()
            if not existing:
                ingredient = Ingredient(**ingredient_data)
                db.add(ingredient)
                print(f"✓ Added: {ingredient_data['name']}")
            else:
                print(f"⊗ Already exists: {ingredient_data['name']}")
        
        db.commit()
        print("\n✅ Sample data added successfully!")
    except Exception as e:
        print(f"❌ Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_sample_data()