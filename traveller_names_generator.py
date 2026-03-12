import random
import streamlit as st

st.set_page_config(page_title="Traveller Name Generator", page_icon="🪐", layout="centered")


def unique_preserve_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result


DATA = {
    "Aslan": {
        "male": unique_preserve_order([
            "A-eah-air-ea-ais",
            "A-eakh-wyu-arl",
            "A-eal-tuh",
            "Ah-er-e-ao-aw",
            "A-ih-kaerl",
            "Air-eal-ail",
            "Ao-eilr-ha",
            "Aokh-hwou-yukh-e",
            "E-a-ail-hkaikh-ftea",
            "Ea-al-htelr",
            "Ea-ao'-yer",
            "Ea-e-ao-al-yo",
            "Ea-e-yor-ea",
            "E-ais-el-al-aorl",
            "E-ais-el-al-aorl",
            "Ei-aokh-a-erl",
            "Ei-arl-eh",
            "Ei-yol-r-au-aorl",
            "He-a-el-hfeal",
            "Healr-eakh-aol",
            "Hfai-akh-ei",
            "Hkao-aolr-ao-ar-hla",
            "Hkya-eikh-ea",
            "Hle-oakh-wyo-eh",
            "Htir-hre-ar-aolr-hkea",
            "Hwaus-ao-ekh",
            "Ih-aokh-e",
            "Ih-e-kyeih",
            "I-oir-wyu-ai-ealr",
            "Iylr-hreal",
            "Kaos-eh-aikh",
            "Khtal-hai-eis-hai",
            "Khyal-htai-ol",
            "Kiyl-al-i-ou",
            "Wao-yos-hte",
            "Yo-eal-hrew",
        ]),
        "female": unique_preserve_order([
            "A-aow-htel-we-al",
            "A-eh-ea-yus-wokh",
            "Ai-aulr-kea",
            "Ai-eh-hre",
            "Ai-ih-hkaoh",
            "ai'-kha-arl",
            "Air-hao-eh-oirl",
            "Ea-ai-ea-res",
            "E-ih-air-hoah",
            "Hfaoh-e",
            "Hfeakh-ka-yo-ei",
            "Hkea-eal",
            "Hkei-ao-yer",
            "Hki-eal-kea",
            "Hkyu-eh-ha-ya-aol",
            "Hlah-o",
            "Hlol-te-i-o-al",
            "Ho-iw-e",
            "Hte-ikh-wyokh",
            "Hter-teah",
            "Htiyl-hkiy-ekh",
            "Iyl-ta-e",
            "Kha-oi-yu",
            "Khta-a-ail-hkei",
            "Khtalr-aj-a-ekh",
            "Khtoukh-ai-al-ktel",
            "Kyu-ear-a-eahk-haorl",
            "ou'-tei",
            "Riw-ow",
            "Se-e-uah-hfe",
            "Tah-yu",
            "Te-e-ih",
            "Wei-a-elh-aoh",
            "Ya-eih-eilr",
            "Yos-ei-eh",
            "Yulr-hour-arl-a",
        ]),
    },
    "Droyne": {
        "male": unique_preserve_order([
            "Ak-kelm-da-e-lef",
            "Ay-he-herk-ix",
            "Aym-e-drayh",
            "Ayr-pi-fay-hilp-ke",
            "Ayrt-fuld-e-drays",
            "Dri-fays-ulm-hem-mid",
            "Elk-sserv-i-old",
            "Fom-le-pi-lelm-ayv",
            "Hef-ray",
            "He-le-tum",
            "Hem-reth-oy-yols",
            "Hos-um",
            "If-kah-e-em",
            "Il-hi-ayk-kru",
            "Irm-ve-tup-fe-tsu",
            "Its-e-ro",
            "Ke-pyul-misk",
            "Ki-orv-i-so-eld",
            "Ko-ik-ith-u",
            "Lay-ras-yum",
            "Lerv-kelk-kep-ald-ayrt",
            "Lm-rkt-nnrs-frx-dp",
            "Lyu-rol-vyu-eld",
            "Me-hi-heh",
            "Mi-ni",
            "Pirt-e-eld-e",
            "Sel-ayx-em",
            "Se-polm",
            "Ssoyt-do",
            "Te-soyld-ip-trek",
            "Tix-ix-mim-nayt",
            "Trilk-se-erk-fesk-si",
            "U-lov-ke",
            "Urf-may-i",
            "Yo-lep",
            "Yulk-e-held-els",
        ]),
        "female": unique_preserve_order([
            "Ayf-en-ker",
            "Aylt-aym-ilm-fem",
            "Ayrm-yup-o",
            "Cr-tri-da-kels",
            "Dro-li-i-fayk",
            "El-lu-ay",
            "Em-ark-ef",
            "Erk-he",
            "Ers-e-ul-dryo",
            "Ev-kelk",
            "E-vox-hep-a",
            "It-su-uld-ssem",
            "I-yus-ayth",
            "Kaylp-hel-urk",
            "Ke-ay-po",
            "Ki-yo-drayld",
            "Koy-fat-ayls",
            "Lel-moy-pro-murk",
            "Le-yulb",
            "Li-rors",
            "Lyum-ed-elk-ay",
            "Nay-ers-eth",
            "Ni-syur-yo-elb",
            "Ok-terk",
            "Or-molb-i-neld",
            "Oy-aylk",
            "Oyrs-aylp",
            "Ri-tryuld-dray",
            "Trif-li-het",
            "Tse-he-e",
            "Twis-lo-tun-kold",
            "Urv-ep",
            "U-suld-soy",
            "Vayrs-kryu-u-dri",
            "Yk-hyurv-kerk",
            "Yuk-hay",
        ]),
    },
    "Human": {
        "male": unique_preserve_order([
            "Jet", "Dylan", "Garrison", "Idris", "Avery", "Rally", "Scotty", "Hawk",
            "Wagner", "Gavin", "Vernet", "Harper", "Brom", "Wolf", "Merlin", "Finlay",
            "Matias", "Preston", "Agost", "Malahki", "Draex", "Tyse", "Allan", "Aarom",
            "Nayel", "Kolt", "Solmon", "Frankyl", "Astram", "Pommel", "Eimir", "Enan",
            "Angar", "Runo", "Kallus", "Alde", "Lydo", "Koberic",
        ]),
        "female": unique_preserve_order([
            "Lyssa", "Delphine", "Diana", "Uma", "Delila", "Eveyln", "Seren", "Vanya",
            "Yana", "Yasmim", "Parker", "Jocasta", "Regine", "Mieke", "Lecia", "Ariana",
            "Megara", "Cammy", "Zelda", "Anya", "Fennife", "Avry", "Evleyen", "Julith",
            "Ziahra", "Ryliane", "Rane", "Idelle", "Iyleen", "Valrie", "Aryn", "Rafyelle",
            "Safestia", "Lysabel", "Nria", "Lowyn", "Keia", "Tamina", "Lilyi", "Wrena",
        ]),
        "surname": unique_preserve_order([
            "Malik", "Caldera", "Llewellyn", "Harcrow", "Avant", "Kader", "Barick",
            "Burcham", "Foxwell", "Phillips", "Basset", "Tindal", "Helsing", "Warwick",
            "Severt", "Diseth", "Nesheim", "Buccheri", "Wyke", "Rhyne", "Leath", "Kiani",
            "Kngston", "Rackham", "Mika", "Holbach", "Drayton", "Girbach", "Stasny",
            "Nesheim", "Vilchis", "Hames", "Amano", "Holtz", "Winslett", "Lockley",
            "Forgrave", "Lien", "Steiger",
        ]),
    },
    "Solomani": {
        "male": unique_preserve_order([
            "Jonathan", "Louis", "Devon", "Arlo", "Anthony", "Brady", "Brandon", "David",
            "Ethan", "Ethan", "Gabriel", "Hayden", "Henry", "Hunter", "Jason", "Juan",
            "Julian", "Kyle", "Landon", "Noah", "Robert", "Sabastian", "Sean", "Tristan",
            "William", "Brent", "Crawford", "Cyd", "Dallon", "Denver", "Knox", "Lamont",
            "Lincoln", "Mitchell", "Montenegro", "Tarin",
        ]),
        "female": unique_preserve_order([
            "Aase", "Alba", "Alyssa", "Angelina", "Arianna", "Ashley", "Autumn", "Avery",
            "Brianna", "Faith", "Gianna", "Glenna", "Isabel", "Jessica", "Kaitlin",
            "Katherine", "Kia", "Kimberly", "Kirima", "Mackenzie", "Madison", "Makayla",
            "Mary", "Montana", "Morgan", "Natalie", "Paige", "Peyton", "Riley", "Sarah",
            "Savannah", "Sydney", "Tara", "Theresa", "Wilma", "Zoey",
        ]),
        "surname": unique_preserve_order([
            "Abbott", "Acuna", "Arra", "Au", "Bahamonde", "Beishline", "Bello", "Benson",
            "Bird", "Bo", "Canedo", "Carreiro", "Castelan", "Chapman", "Coffman", "Colan",
            "Copelan", "Crownover", "Curro", "DaCosta", "DaRocha", "Downing", "Ferreira",
            "Fischer", "Fontes", "Fry", "Fung", "Garduno", "Green", "Henry", "Howell",
            "Hsia", "Jen", "Jin", "Jong", "Jordan", "Lee", "Lemos", "Lemus", "Loo",
            "Lung", "Malich", "Mau", "Mccullough", "Mcintyre", "Mera", "Mueller", "Navia",
            "Noya", "Oliveira", "On", "OuYang", "Padin", "Parga", "Picon", "Picon",
            "Pino", "Richardson", "Santos", "Shannon", "Silva", "Siu", "Skinner", "Tiu",
            "Tse", "Waters", "Wing", "Yee", "Zha", "Zhuang", "Ziegler", "Zou",
        ]),
    },
    "Sword Worlds": {
        "male": unique_preserve_order([
            "Atli", "Audun", "Beiner", "Brand", "Finnvid", "Geitir", "Gest", "Gizor",
            "Glum", "Gnupa", "Gudmund", "Gunnkel", "Gunnlaug", "ylfi", "Halli", "Hallkel",
            "Havard", "Hjort", "Hjorvarth", "Johan", "Ketill", "Olaf", "Onund", "Orn",
            "Sigfast", "Skamkel", "Skapti", "Skard", "Steinbjorn", "Svein", "Svipday",
            "Thorfast", "Torrad", "Unn", "Värmod", "Vestar",
        ]),
        "female": unique_preserve_order([
            "Áshildr", "Ásví", "Bergljot", "Bergthora", "Böðný", "DóttiR", "Eilína",
            "Fastný", "Geirlöð", "Gilla", "GuðælfR", "Gunnheiðr", "Gunnvör", "Hervör",
            "Holmlaug", "Ingileif", "Ingileif", "Ingríðr", "Jófast", "Kolþerna", "Oddlaug",
            "Óleif,Ólæif", "Ormhildr", "Ragnvé", "Ranka", "Ríkvé", "Saldís", "Sesilída",
            "Sigga", "Sigrid", "Skjaldfríðr", "Sniólaug", "Sólveig", "Sölveig", "Steinríðr",
            "Thorunn",
        ]),
        "surname": unique_preserve_order([
            "Aaby", "Aamodt", "Arntzen", "Askeland", "Asker", "Aune", "Backe", "Bakker",
            "Bell", "Berger", "Bjelland", "Brevig", "Bylund", "Dal", "Dullum", "Endresen",
            "Enge", "Engen", "Esse", "Falstad", "Fehn", "Floden", "Franzen", "Frydenlund",
            "Garness", "Garness", "Grendahl", "Gronseth", "Gundersen", "Halse", "Heimark",
            "Henriksen", "Holberg", "Houg", "Hougen", "Huseth", "Jonassen", "Juve",
            "Kjelland", "Kjos", "Krogstad", "Lia", "Lien", "Lyng", "Mehl", "Melby",
            "Mikkelsen", "Myren", "Nordmark", "Nore", "Ose", "Osness", "Overland",
            "Pedersen", "Reinertsen", "Sande", "Schei", "Skaar", "Skramstad", "Slinde",
            "Sogge", "Stai", "Stein", "Stolen", "Storlie", "Sundet", "Tastad", "Thomassen",
            "Varland", "Veen", "Watne", "Wigdahl",
        ]),
    },
    "Vargr": {
        "male": unique_preserve_order([
            "Aegz-o-gnuez-kse-ksuerr",
            "Aerr-zae-zu-zang",
            "Ae-ve-uekh",
            "Ga-gueth-ueng-u-kueghz",
            "Gir-oung-urs-zuer-err-o",
            "Gnourz-aez-uekhs-tuek-zo",
            "Gnu-ae-tong",
            "Go-to-zue-khae-kfoz",
            "Ke-thuez-erz-rik-ouz-gzoks",
            "Kfaeks-aekh-uen-zun-aeng",
            "Khae-suerr-ra-gvoz",
            "Khoz-uets-tsael-sae-ksuers",
            "Kue-zen-uell-ngoe-llu",
            "Llue-tsuz-gvoeng-looz-gzon",
            "Ngue-zuek-uez-theng",
            "Nuth-or-oe-gue-ngo-rruerz",
            "Oes-oe-rraez-zae-nue",
            "Ong-aer-kuen-zoz",
            "On-gi-khung",
            "Ong-kaers-o-koth-err-rrueng",
            "Orr-zue-u-kue",
            "Ors-guz",
            "Or-vaez-khuell-khueth-zu",
            "Rin-ghu-ksuez-ksaer",
            "Soll-lpeljs-zo",
            "Thoez-ngos-zuen-kfu-kueghz",
            "Thung-uegz-ksueng-ghou",
            "Uek-llorrg-nuer-ue-ksaez-rael",
            "Ue-korr-zol-uer-gi-vuez",
            "Uez-vuerrgh-uen-iz",
            "Uz-khoun",
            "Zaell-oz-eng-ae",
            "Zoth-ues-uek",
            "Zuel-tsueth-kue-kokh-oz",
            "Zueng-khu-ong",
            "Zuk-zuerrgh-vaek",
        ]),
        "female": unique_preserve_order([
            "Aer-uen-ong-zaeng-kae",
            "Aerz-uez-e-kuerr-kue-uez",
            "Aez-aeks-uek-ueks",
            "Aez-ueng-oe-kfuks-gvik",
            "Arr-vae",
            "Ek-ath",
            "Ekh-uekhs-sez-vouz-ue",
            "Ghoz-naez",
            "Guekh-gho-thoen-khoerr",
            "In-ker-ung-zi",
            "Khueng-tsorr-vueng-orrg-goz",
            "Kuez-aeng-zou",
            "Oerrg-el-uerrg-rae-roeng",
            "Oerrgh-ue-ro-zerrg-tsaez",
            "Okh-aghz-ez-ueng-aek",
            "Oks-zue-llu-ksor",
            "Ong-koez",
            "On-soks",
            "Orr-uegz-uerrg",
            "Oung-voll-ae-zue",
            "Ouz-bvuen-tsueks-oe",
            "Oz-or-ue-ghoerr",
            "Uekh-zukh-oz-ksaell-gu",
            "Ueks-uerrg",
            "Uer-ksuer-oer-iz-uer",
            "Uerr-ukh-ueng",
            "Uets-lluz-ael",
            "Uez-khaen-gnae",
            "Uez-nueks-orr-iz-ars",
            "Un-kuz-ving-kuez",
            "Un-ouks",
            "Ur-ngue-the-zue-nurz-ksoen",
            "Urrgh-oe-nae-kaeth-err-oe",
            "Vue-roek-vor",
            "Zil-zaek-lu",
            "Zokhs-kfouz-en",
        ]),
    },
    "Vilani": {
        "male": unique_preserve_order([
            "Abtin", "Alvis", "Ankhhaf", "Ardalan", "Balder", "Behrooz", "Cyrus", "Darius",
            "Dipak", "Djau", "Frey", "Gandale", "Gunnar", "Hormoz", "Huni", "Imhotep",
            "Jarl", "Kourosh", "Kumar", "Lakshmi", "Lokeni", "Nataraj", "Nedes", "Othi",
            "Persepolis", "Prakash", "Rahotep", "Rama", "Ranjit", "Sartanit", "Tackona",
            "Tobar", "Tyr", "Unas", "Vidar", "Zindel",
        ]),
        "female": unique_preserve_order([
            "Abtin", "Ahmose", "Anis", "Ardeshir", "Aruna", "Asha", "Bamekete", "Deva",
            "Emmanaia", "Everilda", "Freya", "Frigga", "Gerdya", "Gita", "Gydrra",
            "Heidrun", "Hekenu", "Indroa", "Jaya", "Kasra", "Khety", "Meena", "Nebta",
            "Neferu", "Peneli", "Priya", "Rennefer", "Saga", "Senen", "Shagrun",
            "Sifshira", "Signy", "Sivtalecta", "Talaitha", "Tetisheri", "Valkentana",
        ]),
        "surname": unique_preserve_order([
            "Abdel", "Acantha", "Aella", "Agaue", "Agrona", "Ahurazada", "al Asmari",
            "al Habash", "al Khlaiwi", "al Shahrani", "Aleyn", "Anand", "Awad",
            "Bedegrayne", "Branwen", "Breri", "Cavalon", "Cawvan", "Chauhan", "Coeus",
            "Cotovatre", "Dagonet", "Drystan", "Enki", "Erato", "Euphrosyne", "Euterpe",
            "Farrakhan", "Frollotec", "Goel", "Haddad", "Hamdan", "Hamid", "Hana",
            "Hassan", "Hijaz", "Ibraheem", "Jabir", "Kumar", "Lal", "Letender", "Mahajan",
            "Malik", "Marrock", "Melpomene", "Mittal", "Nimanev", "Ourania", "Parsital",
            "Pelleas", "Percival", "Qasim", "Riontev", "Rivalen", "Roy", "Ryons", "Saleh",
            "Samuel", "Sen", "Sethi", "Shahriar", "Sleiman", "Somayli", "Sulaiman",
            "Surur", "Temiz", "Terpsichore", "Tryamon", "Turk", "Uraniteca", "Vidar",
            "Viviane",
        ]),
    },
    "Zhodani": {
        "male": unique_preserve_order([
            "Aazad", "Aban", "Abbad", "Ajwad", "Askari", "Ayaz", "Ayham", "Ayman", "Basil",
            "Basim", "Diwan", "Fatih", "Haitham", "Hasan", "Hashim", "Humam", "Imad",
            "Isam", "Jasim", "Labib", "Mansur", "Munsif", "Muntasir", "Muslih", "Muslim",
            "Nail", "Numan", "Pasha", "Quds", "Raghib", "Rashad", "Rauf", "Uzaafar",
            "Waiz", "Wasi", "Ziad",
        ]),
        "female": unique_preserve_order([
            "Afifa", "Amal", "Amira", "Areej", "Azhaar", "Azizah", "Azra", "Badr", "Badriya",
            "Bashira", "Farah", "Ghunwah", "Hawwa", "Husna", "Ilham", "Maisun", "Makarim",
            "Manal", "Mariha", "Mawahib", "Mayesa", "Na'ila", "Nafisa", "Nasim", "Qudsia",
            "Radwa", "Raiqa", "Rania", "Salima", "Salma", "Samina", "Shaima", "Shurooq",
            "Tahani", "Wajd", "Zeba",
        ]),
        "surname": unique_preserve_order([
            "Akwal", "Eia Pej", "Al Asmari", "Ekblia", "Al Dalharni", "Elouahabu",
            "Al Deayea", "Entibr De", "Al Dosari", "Ents Jer'fle'da'dal", "Al Dossadi",
            "E'oepl'teiel Zhdiedl", "Al Dwairan", "Erl El", "Al Habash", "Fanz Vel'evl",
            "Al Halou", "Farrakhan", "Al Jaber", "Iafl Zhed", "Al Khlaiwi",
            "Iats Da'plinch'dre", "Al Mawalhad", "Iekr'Janz Krejn'e'zhdi", "Al Mehalel",
            "Ie'nnepl'qri", "Al Mubi", "Ievl'Jdinsh'e'te Az", "Al Mukhtar", "Ismail",
            "Al Mutadee", "Izh'nia'drens", "Al Nubi", "Janj'ikr'afr'chekr", "Kanasani",
            "Al Sabah", "Kepr Zhdedr", "Al Sahhah", "Lap'zaf'cjal'zjdiedl", "Al Temiyat",
            "Nach'Jdar'efl'pa", "Alam", "Niadl'Dlifr'Dlansh'lief", "Alkhaiwani",
            "Pefr Zhdech", "Amin", "Plej'paf'jek'vrekr", "Ash'Jdazant",
            "Plenj'anzh'enzj'dlients", "Atef", "Qlinz'tich'iad Desh'deql", "Baraniq",
            "Rdr'drenzj'fle", "Chiakr'Jdaledr'Jde", "Chtia krech'Danzh'Jdants",
            "Chtiadl'Tanchtavansh", "Chtirfria", "Di'drefl'da", "Dleql'brem'Dadr'drie",
            "Dliakr'Dlefr", "Dra'Jdench'el'Drech", "Drief'Zhdinsh'pliq", "Rostom", "Saleh",
            "Shia Agil", "Shouaa", "Sjtelr'dr'drech'dlef", "Sulimani", "Tiant'dla'ench",
            "Zhdefl'iefl Drenzh'ia Dritl", "Zubromawi",
        ]),
    },
}


def random_names(culture, gender, count=3):
    first_names = DATA[culture][gender]
    surnames = DATA[culture].get("surname")

    count = min(count, len(first_names))
    chosen_first = random.sample(first_names, count)

    if surnames:
        return [f"{name} {random.choice(surnames)}" for name in chosen_first]

    return chosen_first


def render_markdown_table(title, names):
    rows = "\n".join([f"| {name} |" for name in names])
    return f"### {title}\n| Name |\n|---|\n{rows}"


st.title("🪐 Traveller Name Generator")
st.write("Click a culture below to generate **3 male** and **3 female** random names.")

cultures = [
    "Aslan",
    "Droyne",
    "Human",
    "Solomani",
    "Sword Worlds",
    "Vargr",
    "Vilani",
    "Zhodani",
]

# Keep selection in session state
if "selected_culture" not in st.session_state:
    st.session_state.selected_culture = "Aslan"

st.subheader("Choose a culture")

cols = st.columns(4)
for i, culture in enumerate(cultures):
    with cols[i % 4]:
        if st.button(culture, use_container_width=True):
            st.session_state.selected_culture = culture

selected = st.session_state.selected_culture

st.markdown(f"## {selected}")

if st.button("Generate New Names", type="primary", use_container_width=True):
    pass  # just reruns and regenerates below

male_names = random_names(selected, "male", 3)
female_names = random_names(selected, "female", 3)

left, right = st.columns(2)

with left:
    st.markdown(render_markdown_table("Male Names", male_names))

with right:
    st.markdown(render_markdown_table("Female Names", female_names))

st.divider()
st.caption("Names are sampled randomly from the tables you provided. Duplicate entries in the source lists are automatically deduplicated.")
