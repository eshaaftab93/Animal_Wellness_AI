
import streamlit as st
import torch
import torch.nn as nn
from PIL import Image
from torchvision import models, transforms
from ultralytics import YOLO
from pathlib import Path

st.set_page_config(page_title="Fauna AI", page_icon="🐾", layout="wide")

ROOT = Path(__file__).resolve().parent
DEVICE = torch.device("cpu")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#071426,#0B1D35,#102947);
    color: #EAF3FF;
}
.block-container {max-width:1250px;padding-top:2rem;}
h1,h2,h3,p,label {color:#EAF3FF !important;}
.hero,.profile {
    background:linear-gradient(110deg,#102D4D,#164B70);
    padding:25px;border-radius:16px;border:1px solid #28618A;
    margin-bottom:20px;
}
.info-card {
    background:#132B45;border:1px solid #254B6C;
    border-radius:12px;padding:15px;min-height:100px;
    margin-bottom:10px;
}
.info-label {
    color:#78C9E8;font-size:12px;font-weight:700;
    text-transform:uppercase;margin-bottom:7px;
}
.info-value {color:#F0F6FF;font-size:15px;}
.animal-name {color:#64D5F4;font-size:30px;font-weight:800;}
.stButton>button {
    background:linear-gradient(90deg,#087FA9,#16B8D4);
    color:white;border:0;border-radius:10px;
    min-height:48px;font-weight:700;width:100%;
}
div[data-testid="stMetric"] {
    background:#132B45;border:1px solid #254B6C;
    border-radius:12px;padding:10px;
}
</style>
""", unsafe_allow_html=True)

ANIMAL_INFO = {
    "Butterfly": {
        "scientific":"Lepidoptera (order; exact species unknown)",
        "breed":"Species not identified",
        "lifespan":"Adult stage often 2–4 weeks; varies by species",
        "habitat":"Gardens, meadows, forests and grasslands",
        "environment":"Warm environments with suitable host plants",
        "origin":"Found worldwide",
        "diet":"Adults feed on nectar; caterpillars eat host plants",
        "behaviour":"Flying, feeding, basking and sometimes migrating",
        "physical":"Six legs, two pairs of wings and antennae",
        "specialty":"Complete metamorphosis",
        "care":"Wild butterflies need suitable flowers and host plants",
        "conservation":"Varies by species"
    },
    "Cat": {
        "scientific":"Felis catus",
        "breed":"Not identified",
        "lifespan":"12–18 years",
        "habitat":"Domestic homes",
        "environment":"Safe indoor spaces with shelter and clean water",
        "origin":"Domesticated from wildcats",
        "diet":"Obligate carnivore",
        "behaviour":"Curious, playful and independent",
        "physical":"Fur, retractable claws, whiskers and flexible spine",
        "specialty":"Excellent night vision and hearing",
        "care":"Balanced food, water, vaccination and grooming",
        "conservation":"Domesticated animal"
    },
    "Chicken": {
        "scientific":"Gallus gallus domesticus",
        "breed":"Chicken breed model not trained",
        "lifespan":"5–10 years",
        "habitat":"Farms and poultry yards",
        "environment":"Dry, ventilated shelter",
        "origin":"Red junglefowl of South and Southeast Asia",
        "diet":"Seeds, grains, insects and poultry feed",
        "behaviour":"Scratching, pecking and flock behaviour",
        "physical":"Feathers, beak, wings and comb",
        "specialty":"Egg laying",
        "care":"Clean shelter, balanced feed and water",
        "conservation":"Domesticated animal"
    },
    "Cow": {
        "scientific":"Bos taurus",
        "breed":"Cattle breed model not trained",
        "lifespan":"15–20 years",
        "habitat":"Grasslands, pastures and farms",
        "environment":"Grazing areas, shade and clean water",
        "origin":"Domesticated from wild aurochs",
        "diet":"Herbivore; grass and hay",
        "behaviour":"Grazing, resting and herd interaction",
        "physical":"Large body, cloven hooves and long tail",
        "specialty":"Four-compartment stomach",
        "care":"Nutritious forage, water and veterinary care",
        "conservation":"Domesticated animal"
    },
    "Dog": {
        "scientific":"Canis lupus familiaris",
        "breed":"Not identified",
        "lifespan":"10–13 years; varies by breed",
        "habitat":"Homes and human-managed environments",
        "environment":"Safe shelter and exercise space",
        "origin":"Domesticated from ancient wolf populations",
        "diet":"Balanced dog food",
        "behaviour":"Social, alert, playful and trainable",
        "physical":"Four limbs, fur, tail and strong sense of smell",
        "specialty":"Highly developed sense of smell",
        "care":"Balanced diet, exercise, training and grooming",
        "conservation":"Domesticated animal"
    },
    "Elephant": {
        "scientific":"Elephantidae (family; exact species unknown)",
        "breed":"Species identification required",
        "lifespan":"60–70 years",
        "habitat":"African savannas and Asian forests",
        "environment":"Large natural landscapes with water",
        "origin":"Africa and Asia",
        "diet":"Herbivore; grasses, leaves, bark and fruit",
        "behaviour":"Social and intelligent",
        "physical":"Large body, trunk, broad ears and sometimes tusks",
        "specialty":"Trunk used for grasping and drinking",
        "care":"Protected natural habitat",
        "conservation":"Varies by species"
    },
    "Horse": {
        "scientific":"Equus ferus caballus",
        "breed":"Horse breed model not trained",
        "lifespan":"25–30 years",
        "habitat":"Grasslands and pastures",
        "environment":"Open space, shelter and clean water",
        "origin":"Eurasian steppes",
        "diet":"Herbivore; grass and hay",
        "behaviour":"Grazing, running, resting and herd interaction",
        "physical":"Long legs, hooves, mane and tail",
        "specialty":"Speed and endurance",
        "care":"Forage, hoof care, grooming and veterinary checks",
        "conservation":"Domesticated animal"
    },
    "Sheep": {
        "scientific":"Ovis aries",
        "breed":"Sheep breed model not trained",
        "lifespan":"10–12 years",
        "habitat":"Grasslands and farms",
        "environment":"Grazing land and shelter",
        "origin":"Fertile Crescent region",
        "diet":"Herbivore; grass and hay",
        "behaviour":"Grazing and flock interaction",
        "physical":"Wool or hair coat and cloven hooves",
        "specialty":"Wool, meat and milk production in different breeds",
        "care":"Shelter, grazing, shearing and health checks",
        "conservation":"Domesticated animal"
    },
    "Spider": {
        "scientific":"Araneae (order; exact species unknown)",
        "breed":"Species not identified",
        "lifespan":"Months to several years, depending on species",
        "habitat":"Gardens, forests and buildings",
        "environment":"Sheltered places with access to prey",
        "origin":"Found worldwide",
        "diet":"Mostly insects and small animals",
        "behaviour":"Web building or active hunting",
        "physical":"Eight legs and two main body sections",
        "specialty":"Produces silk",
        "care":"Wild spiders should generally remain in their habitat",
        "conservation":"Varies by species"
    },
    "Squirrel": {
        "scientific":"Sciuridae (family; exact species unknown)",
        "breed":"Species not identified",
        "lifespan":"Often 5–10 years in the wild",
        "habitat":"Woodlands, forests and parks",
        "environment":"Trees, vegetation and nesting sites",
        "origin":"Various regions worldwide",
        "diet":"Nuts, seeds, fruits and fungi",
        "behaviour":"Climbing, foraging and storing food",
        "physical":"Rodent with sharp claws and bushy tail",
        "specialty":"Agile climbing and food storage",
        "care":"Wild squirrels need natural habitat",
        "conservation":"Varies by species"
    }
}

@st.cache_resource
def get_transform():
    return transforms.Compose([
        transforms.Resize((160,160)),
        transforms.ToTensor(),
        transforms.Normalize(
            [0.485,0.456,0.406],
            [0.229,0.224,0.225]
        )
    ])

def classify_image(image, net, classes):
    tensor = get_transform()(image.convert("RGB")).unsqueeze(0)
    with torch.no_grad():
        output = net(tensor)
        probabilities = torch.softmax(output,dim=1)[0]
    index = int(probabilities.argmax())
    return classes[index],float(probabilities[index])*100

@st.cache_resource
def load_ai():
    animal_path = ROOT/"models"/"animal_classifier.pth"
    breed_path = ROOT/"models"/"breed_classifier_finetuned.pth"
    yolo_path = ROOT/"yolo11n.pt"

    for path in [animal_path,breed_path,yolo_path]:
        if not path.exists():
            raise FileNotFoundError(f"Model file missing: {path}")

    animal_ckpt = torch.load(animal_path,map_location=DEVICE)
    animal_classes = animal_ckpt["classes"]
    animal_net = models.mobilenet_v3_small(weights=None)
    animal_net.classifier[3] = nn.Linear(
        animal_net.classifier[3].in_features,
        len(animal_classes)
    )
    animal_net.load_state_dict(animal_ckpt["model_state_dict"])
    animal_net.eval()

    breed_ckpt = torch.load(breed_path,map_location=DEVICE)
    breed_classes = breed_ckpt["class_names"]
    breed_net = models.mobilenet_v3_small(weights=None)
    breed_net.classifier[3] = nn.Linear(
        breed_net.classifier[3].in_features,
        len(breed_classes)
    )
    breed_net.load_state_dict(breed_ckpt["model_state_dict"])
    breed_net.eval()

    yolo = YOLO(str(yolo_path))
    return yolo,animal_net,animal_classes,breed_net,breed_classes

def make_item(animal,image,confidence,method,breed_net,breed_classes):
    item = {
        "animal":animal,
        "image":image,
        "confidence":confidence,
        "method":method,
        "breed":ANIMAL_INFO[animal]["breed"],
        "breed_confidence":None
    }
    if animal in ("Cat","Dog"):
        breed,breed_conf = classify_image(image,breed_net,breed_classes)
        item["breed"] = breed.replace("_"," ").title()
        item["breed_confidence"] = breed_conf
    return item

st.markdown("""
<div class="hero">
    <div class="animal-name">🐾 FAUNA AI</div>
    <h3>Animal Intelligence & Wellness System</h3>
    <p>AI-powered animal identification, breed classification and biological information.</p>
</div>
""",unsafe_allow_html=True)

st.markdown("### Animal Image Analysis")
uploaded = st.file_uploader(
    "Upload animal image",
    type=["jpg","jpeg","png"]
)

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    col1,col2 = st.columns([1,1.5])

    with col1:
        st.image(image,caption="Uploaded animal",use_container_width=True)

    with col2:
        st.write("Upload a clear animal photograph.")
        analyze = st.button("ANALYZE ANIMAL")

    if analyze:
        try:
            yolo,animal_net,animal_classes,breed_net,breed_classes = load_ai()

            with st.spinner("AI is analyzing the image..."):
                results = yolo.predict(
                    source=image,
                    conf=0.15,
                    verbose=False
                )

                yolo_map = {
                    "cat":"Cat",
                    "dog":"Dog",
                    "horse":"Horse",
                    "sheep":"Sheep",
                    "cow":"Cow",
                    "elephant":"Elephant"
                }

                found = []

                for result in results:
                    for box in result.boxes:
                        name = str(yolo.names[int(box.cls[0])]).lower()

                        if name not in yolo_map:
                            continue

                        x1,y1,x2,y2 = map(int,box.xyxy[0].tolist())
                        x1=max(0,x1)
                        y1=max(0,y1)
                        x2=min(image.width,x2)
                        y2=min(image.height,y2)

                        if x2<=x1 or y2<=y1:
                            continue

                        crop = image.crop((x1,y1,x2,y2))
                        animal = yolo_map[name]
                        confidence = float(box.conf[0])*100

                        found.append(
                            make_item(
                                animal,crop,confidence,
                                "YOLO11n detection",
                                breed_net,breed_classes
                            )
                        )

                if not found:
                    predicted,confidence = classify_image(
                        image,animal_net,animal_classes
                    )
                    animal = str(predicted).strip().title()

                    if animal not in ANIMAL_INFO:
                        raise ValueError(
                            f"Unknown animal category: {animal}"
                        )

                    found.append(
                        make_item(
                            animal,image,confidence,
                            "MobileNetV3-Small classification",
                            breed_net,breed_classes
                        )
                    )

                st.session_state["animal_results"] = found

        except Exception as e:
            st.error(f"AI analysis error: {e}")

if st.session_state.get("animal_results"):
    st.divider()
    st.markdown("## Identification Report")

    fields = [
        ("Breed / Species","breed"),
        ("Scientific Name","scientific"),
        ("Average Lifespan","lifespan"),
        ("Habitat","habitat"),
        ("Environment","environment"),
        ("Origin","origin"),
        ("Diet","diet"),
        ("Typical Behaviour","behaviour"),
        ("Physical Characteristics","physical"),
        ("Special Features","specialty"),
        ("Care Requirements","care"),
        ("Conservation Status","conservation")
    ]

    for number,item in enumerate(
        st.session_state["animal_results"],start=1
    ):
        animal = item["animal"]
        info = ANIMAL_INFO[animal]

        st.markdown(f"""
        <div class="profile">
            <div class="info-label">ANIMAL REPORT {number}</div>
            <div class="animal-name">{animal}</div>
            <div>{info['scientific']}</div>
        </div>
        """,unsafe_allow_html=True)

        photo_col,details_col = st.columns([0.8,2])

        with photo_col:
            st.image(item["image"],use_container_width=True)
            st.metric("AI Confidence",f"{item['confidence']:.2f}%")
            st.caption(item["method"])

            if item["breed_confidence"] is not None:
                st.metric(
                    "Breed Confidence",
                    f"{item['breed_confidence']:.2f}%"
                )

        with details_col:
            st.markdown("### Animal Overview")

            display_info = dict(info)
            display_info["breed"] = item["breed"]

            for start in range(0,len(fields),2):
                columns = st.columns(2)
                for column,(label,key) in zip(
                    columns,fields[start:start+2]
                ):
                    with column:
                        st.markdown(f"""
                        <div class="info-card">
                            <div class="info-label">{label}</div>
                            <div class="info-value">{display_info[key]}</div>
                        </div>
                        """,unsafe_allow_html=True)

        st.divider()

    st.caption(
        "Typical behaviour is reference information, not actual action recognition. "
        "The breed model supports its 37 trained Cat/Dog classes only."
    )
else:
    st.markdown("""
    <div class="profile">
        <div class="animal-name">Welcome to Fauna AI</div>
        <p>Upload an animal image and click Analyze Animal to view its identification report.</p>
    </div>
    """,unsafe_allow_html=True)

st.markdown("""
<hr>
<div style="text-align:center;color:#7898B5;font-size:12px;">
FAUNA AI · YOLO11n + MobileNetV3-Small + Fine-tuned Breed Classifier
</div>
""",unsafe_allow_html=True)
