
ANIMAL_PROFILES = {

    "Cat": {
        "scientific_name": "Felis catus",
        "lifespan": "12–18 years",
        "habitat": "Domestic homes, farms and urban environments",
        "environment": "Domestic and adaptable environments",
        "origin": "Domesticated in the Near East",
        "diet": "Carnivore; meat and animal protein",
        "behaviour": "Curious, independent, playful and territorial",
        "physical_characteristics": "Fur, whiskers, sharp claws and flexible body",
        "specialty": "Excellent night vision and hunting abilities",
        "care": "Balanced food, clean water, grooming and veterinary checkups"
    },

    "Dog": {
        "scientific_name": "Canis lupus familiaris",
        "lifespan": "10–13 years (varies by breed)",
        "habitat": "Domestic homes, farms and working environments",
        "environment": "Adaptable to different living environments",
        "origin": "Domesticated from ancient wolf populations",
        "diet": "Omnivorous; balanced animal-based and plant-based nutrition",
        "behaviour": "Social, loyal, intelligent and playful",
        "physical_characteristics": "Fur, four legs, tail and highly developed sense of smell",
        "specialty": "Tracking, guarding, companionship and assistance",
        "care": "Balanced food, exercise, grooming and vaccinations"
    },

    "Horse": {
        "scientific_name": "Equus caballus",
        "lifespan": "25–30 years",
        "habitat": "Grasslands, farms and open fields",
        "environment": "Open spaces with shelter and pasture",
        "origin": "Domesticated in the Eurasian Steppe",
        "diet": "Herbivore; grass, hay and forage",
        "behaviour": "Social, alert, active and herd-oriented",
        "physical_characteristics": "Strong legs, hooves, mane and long tail",
        "specialty": "Speed, transportation and riding",
        "care": "Proper feed, hoof care, exercise and veterinary attention"
    },

    "Butterfly": {
        "scientific_name": "Lepidoptera (order; species varies)",
        "lifespan": "Usually 2–4 weeks as an adult; varies by species",
        "habitat": "Gardens, forests, meadows and tropical regions",
        "environment": "Areas with flowering plants and suitable host plants",
        "origin": "Found naturally across many regions worldwide",
        "diet": "Adults mainly consume nectar; caterpillars eat leaves",
        "behaviour": "Flying, feeding, pollinating and migration in some species",
        "physical_characteristics": "Six legs, antennae and two pairs of scaled wings",
        "specialty": "Pollination and complete metamorphosis",
        "care": "Protect host plants and avoid harmful pesticides"
    },

    "Chicken": {
        "scientific_name": "Gallus gallus domesticus",
        "lifespan": "5–10 years (varies by breed and conditions)",
        "habitat": "Farms, poultry houses and domestic environments",
        "environment": "Sheltered spaces with access to outdoor areas",
        "origin": "Domesticated from red junglefowl in South Asia",
        "diet": "Omnivore; grains, seeds, insects and vegetation",
        "behaviour": "Social, ground-scratching and flock-oriented",
        "physical_characteristics": "Feathers, beak, wings, comb and two legs",
        "specialty": "Egg production and meat",
        "care": "Clean shelter, balanced feed, water and disease prevention"
    },

    "Cow": {
        "scientific_name": "Bos taurus",
        "lifespan": "15–20 years",
        "habitat": "Grasslands, farms and pastures",
        "environment": "Pastures with shelter and clean water",
        "origin": "Domesticated from wild aurochs",
        "diet": "Herbivore; grass, hay and forage",
        "behaviour": "Social, grazing and herd-oriented",
        "physical_characteristics": "Large body, four legs, hooves and usually horns",
        "specialty": "Milk production and agricultural use",
        "care": "Nutritious feed, clean water, shelter and veterinary care"
    },

    "Elephant": {
        "scientific_name": "Elephantidae (family; species varies)",
        "lifespan": "60–70 years (varies by species)",
        "habitat": "African savannas, forests and Asian forests",
        "environment": "Large natural habitats with water and vegetation",
        "origin": "Africa and Asia, depending on species",
        "diet": "Herbivore; grasses, leaves, bark and fruits",
        "behaviour": "Intelligent, social and family-oriented",
        "physical_characteristics": "Large body, trunk, tusks in some individuals and large ears",
        "specialty": "Powerful trunk, memory and complex social behaviour",
        "care": "Wild elephants need protected habitats and conservation"
    },

    "Sheep": {
        "scientific_name": "Ovis aries",
        "lifespan": "10–12 years",
        "habitat": "Grasslands, farms and mountain pastures",
        "environment": "Open grazing areas with shelter",
        "origin": "Domesticated from wild mouflon populations in Southwest Asia",
        "diet": "Herbivore; grass, hay and other vegetation",
        "behaviour": "Social, flock-oriented and grazing",
        "physical_characteristics": "Woolly coat, four legs and hooves",
        "specialty": "Wool, milk and meat production",
        "care": "Shearing, hoof trimming, proper feed and veterinary care"
    },

    "Spider": {
        "scientific_name": "Araneae (order; species varies)",
        "lifespan": "Usually 1–3 years; varies greatly by species",
        "habitat": "Forests, gardens, grasslands and buildings",
        "environment": "Terrestrial environments with prey and shelter",
        "origin": "Found worldwide except Antarctica",
        "diet": "Carnivore; mainly insects and other small animals",
        "behaviour": "Hunting, web-building and hiding",
        "physical_characteristics": "Eight legs, two main body sections and no antennae",
        "specialty": "Silk production and natural pest control",
        "care": "Species-specific habitat and safe handling"
    },

    "Squirrel": {
        "scientific_name": "Sciuridae (family; species varies)",
        "lifespan": "Usually 5–10 years in the wild; varies by species",
        "habitat": "Forests, woodlands, parks and gardens",
        "environment": "Tree-rich environments with nesting spaces",
        "origin": "Native species occur across many parts of the world",
        "diet": "Omnivorous; nuts, seeds, fruits, fungi and sometimes insects",
        "behaviour": "Active, climbing, food-storing and alert",
        "physical_characteristics": "Bushy tail, sharp claws and strong hind legs",
        "specialty": "Tree climbing and food caching",
        "care": "Protect natural habitat and avoid feeding unsuitable foods"
    }
}


def get_animal_profile(animal_name):

    animal_name = str(animal_name).strip().title()

    return ANIMAL_PROFILES.get(
        animal_name,
        {
            "scientific_name": "Not available",
            "lifespan": "Not available",
            "habitat": "Not available",
            "environment": "Not available",
            "origin": "Not available",
            "diet": "Not available",
            "behaviour": "Not available",
            "physical_characteristics": "Not available",
            "specialty": "Not available",
            "care": "Not available"
        }
    )
