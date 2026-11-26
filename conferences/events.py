"""Conferences for the Centre for Digital Neurotechnology, Dec 2026 - Dec 2027.

Checked on the events' own websites on 26 November 2026, except where
src is "secondary". Themes: model (modelling and computing), neuro
(neuroscience and neurotechnology), data (data, AI and imaging), innov
(innovation and industry). Regions: Nordic, Europe, NA, Other.
"""

CHECKED = "2026-11-26"

# name, short, start, end, place, region, theme, url, why, deadlines [(iso, what)],
# optional: note (closed deadlines or caveats), src ("secondary"), when (text if no dates)
E = []


def ev(
    name,
    short,
    start,
    end,
    place,
    region,
    theme,
    url,
    why,
    deadlines=(),
    note="",
    src="",
    when="",
):
    E.append(
        {
            "name": name,
            "short": short,
            "start": start,
            "end": end,
            "place": place,
            "region": region,
            "theme": theme,
            "url": url,
            "why": why,
            "deadlines": [list(d) for d in deadlines],
            "note": note,
            "src": src,
            "when": when,
        }
    )


# December 2026
ev(
    "HealthTech Investor Summit",
    "",
    "2026-11-30",
    "2026-12-02",
    "Bruges, Belgium",
    "Europe",
    "innov",
    "https://healthtechinvestorsummit.com/",
    "Medtech and digital-health investors; listed by the European Innovation Council",
    note="Pitch selection closed",
)
ev(
    "Conference on Neural Information Processing Systems",
    "NeurIPS 2026",
    "2026-12-06",
    "2026-12-12",
    "Sydney, Australia; also Atlanta and Paris",
    "Other",
    "data",
    "https://neurips.cc/Conferences/2026/Dates",
    "Machine learning, scientific machine learning and brain-inspired AI",
    note="Submissions closed",
)
ev(
    "Opening of the national hub for brain research",
    "",
    "2026-12-11",
    "2026-12-11",
    "Lysaker, Oslo, and online",
    "Nordic",
    "neuro",
    "https://www.forskningsradet.no/arrangementer/2026/apning-nasjonal-hub-hjerneforskning/",
    "Launch of Norway's national collaboration on brain research and innovation (Research Council and Hjernerådet)",
    deadlines=[("2026-12-09", "Registration")],
)
ev(
    "Golgi School: Brain digital twins, a roadmap to clinical adoption",
    "",
    "2026-12-13",
    "2026-12-18",
    "Erice, Italy",
    "Europe",
    "model",
    "https://erice-golgi.org/",
    "Brain digital twins and their clinical use",
    deadlines=[("2026-12-04", "Abstracts")],
)

# January 2027
ev(
    "Northern Lights Deep Learning Conference",
    "NLDL 2027",
    "2027-01-11",
    "2027-01-15",
    "Tromsø, Norway",
    "Nordic",
    "data",
    "https://www.nldl.org/",
    "The Nordic deep learning conference, supported by NORA",
    note="Submissions closed",
)
ev(
    "North American Neuromodulation Society annual meeting",
    "NANS 2027",
    "2027-01-21",
    "2027-01-24",
    "Las Vegas, USA",
    "NA",
    "neuro",
    "https://www.nans.org/abstracts/",
    "Clinical neuromodulation and the neuromodulation industry",
    note="Abstracts closed",
)

# February 2027
ev(
    "Norway Life Science",
    "",
    "2027-02-09",
    "2027-02-10",
    "Oslo, Norway",
    "Nordic",
    "innov",
    "https://www.uio.no/english/research/strategic-research-areas/life-science/norway-life-science-conference/",
    "Norway's main life-science and health innovation meeting, with Norway Health Tech",
    note="Free; registration opens in December",
)
ev(
    "SPIE Medical Imaging",
    "",
    "2027-02-14",
    "2027-02-18",
    "Vancouver, Canada",
    "NA",
    "data",
    "https://spie.org/MI",
    "Medical image analysis and image-based modelling",
    note="Abstracts closed",
)
ev(
    "Biophysical Society Annual Meeting",
    "BPS 2027",
    "2027-02-20",
    "2027-02-24",
    "Philadelphia, USA",
    "NA",
    "model",
    "https://www.biophysics.org/2027meeting",
    "Neuronal electrophysiology, ion channels and drug effects",
    deadlines=[("2027-01-05", "Late abstracts (posters)")],
)
ev(
    "International Brain Stimulation Conference",
    "",
    "2027-02-21",
    "2027-02-24",
    "Lyon, France",
    "Europe",
    "neuro",
    "https://www.elsevier.com/events/conferences/all/international-brain-stimulation-conference",
    "Brain stimulation, including model-guided targeting",
    deadlines=[("2026-12-04", "Early registration")],
    note="Posters and symposia closed",
)
ev(
    "SIAM Conference on Computational Science and Engineering",
    "CSE27",
    "2027-02-22",
    "2027-02-26",
    "Pittsburgh, USA",
    "NA",
    "model",
    "https://www.siam.org/conferences-events/siam-conferences/cse27/",
    "Finite elements, uncertainty quantification, scientific machine learning and biomedical computing",
    deadlines=[("2027-01-29", "Early registration")],
    note="Abstracts closed",
)

# March 2027
ev(
    "European Neuroscience Innovation Forum",
    "ENIF",
    "2027-03-02",
    "2027-03-02",
    "Zurich, Switzerland",
    "Europe",
    "innov",
    "https://sachsforum.com/events/2nd-enif",
    "Investors, licensing and partnering in neuroscience and neurotechnology",
)
ev(
    "Computational and Systems Neuroscience",
    "Cosyne 2027",
    "2027-03-11",
    "2027-03-16",
    "Montréal, Canada",
    "NA",
    "neuro",
    "https://www.cosyne.org",
    "Computational and systems neuroscience",
    note="Abstracts closed",
)
ev(
    "International Conference on Alzheimer's and Parkinson's Diseases",
    "AD/PD 2027",
    "2027-03-16",
    "2027-03-20",
    "Barcelona, Spain, and online",
    "Europe",
    "neuro",
    "https://adpd.kenes.com/",
    "Mechanisms of dementia, including brain clearance",
    deadlines=[("2026-12-09", "Early registration")],
    note="Abstracts closed",
)
ev(
    "Göttingen Meeting of the German Neuroscience Society",
    "NWG 2027",
    "2027-03-17",
    "2027-03-19",
    "Göttingen, Germany",
    "Europe",
    "neuro",
    "https://www.nwg-info.de/en/node/16086",
    "A large biennial European neuroscience meeting",
    note="The German page gives 17–20 March",
)

# April 2027
ev(
    "BIO-Europe Spring, with LSX Investival Europe",
    "",
    "2027-04-05",
    "2027-04-08",
    "Lyon, France",
    "Europe",
    "innov",
    "https://informaconnect.com/bioeurope-spring/",
    "Partnering and fundraising for life-science spin-outs",
)
ev(
    "Computer Methods in Biomechanics and Biomedical Engineering",
    "CMBBE 2027",
    "2027-04-06",
    "2027-04-09",
    "Ghent, Belgium",
    "Europe",
    "model",
    "https://www.cmbbe-symposium.com/2027/",
    "Computational biomechanics, cardiovascular and brain modelling, digital twins",
    deadlines=[("2026-11-30", "Abstracts")],
)
ev(
    "Neuro-Inspired Computational Elements",
    "NICE 2027",
    "2027-04-06",
    "2027-04-09",
    "Brighton, UK",
    "Europe",
    "data",
    "https://niceworkshop.org/nice-2027/",
    "Brain-inspired AI and neuromorphic computing",
    deadlines=[("2026-12-01", "Papers"), ("2027-02-01", "Late-breaking abstracts")],
)
ev(
    "Bioelectronic Medicine Forum",
    "",
    "2027-04-13",
    "2027-04-13",
    "New York, USA",
    "NA",
    "innov",
    "https://neurotechreports.com/events",
    "Bioelectronics and neuromodulation industry and investors",
)
ev(
    "Nordic Conference of Clinical Neurophysiology",
    "NCCN 2027",
    "2027-04-14",
    "2027-04-16",
    "Uppsala, Sweden",
    "Nordic",
    "neuro",
    "https://www.uu.se/en/department/medical-sciences/events",
    "Nordic EEG and clinical neurophysiology; neural data",
)
ev(
    "European Symposium on Artificial Neural Networks",
    "ESANN 2027",
    "2027-04-21",
    "2027-04-23",
    "Bruges, Belgium, and online",
    "Europe",
    "data",
    "https://www.esann.org/",
    "Neural networks and machine learning",
    note="Papers closed",
)
ev(
    "BNA International Festival of Neuroscience",
    "BNA2027",
    "2027-04-25",
    "2027-04-28",
    "Belfast, UK",
    "Europe",
    "neuro",
    "https://www.bna.org.uk/events/bna2027-international-festival-of-neuroscience.html",
    "Broad European neuroscience",
    deadlines=[
        ("2026-11-30", "Early registration"),
        ("2027-01-31", "Posters and bursaries"),
    ],
)
ev(
    "International Conference on Learning Representations",
    "ICLR 2027",
    "2027-04-26",
    "2027-04-30",
    "North America, west coast (city not yet announced)",
    "NA",
    "data",
    "https://iclr.cc/Conferences/2027",
    "Machine learning",
    note="Papers closed",
)

# May 2027
ev(
    "ISMRM & ISMRT Annual Meeting",
    "ISMRM 2027",
    "2027-05-08",
    "2027-05-13",
    "Vancouver, Canada",
    "NA",
    "data",
    "https://www.ismrm.org/27m/",
    "MRI of brain fluids and clearance, and MRI-based patient-specific models",
    note="Abstracts closed",
)
ev(
    "Brain & Brain PET (cerebral blood flow, metabolism and function)",
    "ISCBFM 2027",
    "2027-05-09",
    "2027-05-12",
    "Suzhou, China",
    "Other",
    "neuro",
    "https://iscbfm.memberclicks.net/brain-2027",
    "Cerebral blood flow, cerebrovascular physiology and brain clearance",
    deadlines=[("2026-12-18", "Abstracts")],
)
ev(
    "MedTech Forum",
    "",
    "2027-05-10",
    "2027-05-11",
    "Rome, Italy",
    "Europe",
    "innov",
    "https://www.themedtechforum.eu/",
    "European medtech industry and policy",
)
ev(
    "LSX Nordic Congress",
    "",
    "2027-05-13",
    "2027-05-14",
    "Copenhagen, Denmark",
    "Nordic",
    "innov",
    "https://informaconnect.com/lsx-nordic-congress/",
    "Nordic life-science investors and partnering",
    note="Some pages give 18–19 May",
)
ev(
    "IEEE International Conference on Acoustics, Speech and Signal Processing",
    "ICASSP 2027",
    "2027-05-16",
    "2027-05-21",
    "Toronto, Canada",
    "NA",
    "data",
    "https://2027.ieeeicassp.org/",
    "Signal processing, including graph signal processing and tensors",
    note="Papers closed",
)
ev(
    "Verification, Validation and Uncertainty Quantification Symposium",
    "ASME VVUQ 2027",
    "2027-05-17",
    "2027-05-20",
    "Nashville, USA",
    "NA",
    "model",
    "https://event.asme.org/VandV",
    "Credibility of in-silico models, with tracks on medical devices and digital twins",
    deadlines=[("2027-01-11", "Full papers")],
    note="Abstracts closed",
)
ev(
    "NetSci",
    "NetSci 2027",
    "2027-05-17",
    "2027-05-21",
    "Dresden, Germany",
    "Europe",
    "data",
    "https://netsci2027.github.io/",
    "Network science",
    deadlines=[("2026-12-01", "Abstracts")],
)
ev(
    "European Stroke Organisation Conference",
    "ESOC 2027",
    "2027-05-19",
    "2027-05-21",
    "Vienna, Austria",
    "Europe",
    "neuro",
    "https://eso-stroke.org/esoc2027/",
    "Stroke and cerebrovascular research",
    deadlines=[("2027-01-19", "Abstracts"), ("2027-02-25", "Late-breaking abstracts")],
)
ev(
    "Neural Interfaces",
    "NI 2027",
    "2027-05-20",
    "2027-05-22",
    "Arlington, USA",
    "NA",
    "neuro",
    "https://www.nans.org/neural-interfaces/",
    "Neural interfaces, brain–computer interfaces and neuromodulation",
    deadlines=[("2027-02-17", "Abstracts")],
)
ev(
    "SIAM Conference on Applied Linear Algebra",
    "LA27",
    "2027-05-24",
    "2027-05-28",
    "Long Beach, USA",
    "NA",
    "data",
    "https://www.siam.org/conferences-events/siam-conferences/la27/",
    "Tensor decompositions and low-rank methods",
)
ev(
    "IEEE International Symposium on Biomedical Imaging",
    "ISBI 2027",
    "2027-05-25",
    "2027-05-28",
    "Lausanne, Switzerland",
    "Europe",
    "data",
    "https://biomedicalimaging.org/2027/",
    "Biomedical imaging",
    deadlines=[("2027-02-01", "One-page abstracts")],
    note="Papers closed",
)
ev(
    "European chapters of the International Neuromodulation Society",
    "e-INS 2027",
    "2027-05-26",
    "2027-05-29",
    "Brussels, Belgium",
    "Europe",
    "neuro",
    "https://e-ins.org/",
    "European clinical neuromodulation and industry",
    note="Abstracts closed",
)
ev(
    "FENS Regional Meeting",
    "FRM 2027",
    "2027-05-26",
    "2027-05-29",
    "Istanbul, Türkiye",
    "Europe",
    "neuro",
    "https://frm2027.org/",
    "The European neuroscience federation's meeting in odd years",
    deadlines=[("2027-01-21", "Abstracts"), ("2027-02-07", "Travel grants")],
)

# June 2027
ev(
    "ConnectToBrain Conference",
    "",
    "2027-06-06",
    "2027-06-08",
    "Espoo, Finland",
    "Nordic",
    "neuro",
    "https://www.aalto.fi/en/events/connecttobrain-conference-2027",
    "Closed-loop EEG and brain stimulation; model-guided stimulation in the Nordics",
    deadlines=[("2027-01-31", "Abstracts")],
)
ev(
    "DANDRITE Symposium: The Connected Brain",
    "",
    "2027-06-07",
    "2027-06-09",
    "Aarhus, Denmark",
    "Nordic",
    "neuro",
    "https://dandrite.au.dk/news/events/dandrite-symposium-2027",
    "Nordic neuroscience symposium",
)
ev(
    "International BCI Meeting",
    "BCI 2027",
    "2027-06-07",
    "2027-06-10",
    "Šibenik, Croatia",
    "Europe",
    "neuro",
    "https://bcisociety.org/bci-meeting/",
    "Brain–computer and neural interfaces",
    deadlines=[("2027-01-15", "Abstracts")],
)
ev(
    "Scandinavian Conference on Image Analysis",
    "SCIA 2027",
    "2027-06-07",
    "2027-06-11",
    "Gjøvik, Norway",
    "Nordic",
    "data",
    "https://scia2027.org/",
    "Nordic image analysis",
    deadlines=[("2027-01-26", "Papers"), ("2027-02-28", "Abstracts")],
)
ev(
    "European Academy of Neurology Congress",
    "EAN 2027",
    "2027-06-12",
    "2027-06-15",
    "Gothenburg, Sweden",
    "Nordic",
    "neuro",
    "https://www.ean.org/congress2027",
    "Clinical neurology: dementia, stroke and hydrocephalus",
    deadlines=[("2027-01-14", "Abstracts")],
)
ev(
    "Uncertainty Quantification in Computational Science and Engineering",
    "UNCECOMP 2027",
    "2027-06-13",
    "2027-06-16",
    "Crete, Greece",
    "Europe",
    "model",
    "https://2027.uncecomp.org/",
    "Uncertainty quantification for computational models",
    deadlines=[("2026-11-30", "Abstracts")],
)
ev(
    "Scandinavian Symposium on Chemometrics",
    "SSC 2027",
    "2027-06-13",
    "2027-06-16",
    "Lappeenranta, Finland",
    "Nordic",
    "data",
    "https://www.lut.fi/en/ssc2027",
    "Chemometrics and multiway data fusion",
    deadlines=[("2027-03-03", "Abstracts")],
)
ev(
    "Virtual Imaging Trials in Medicine",
    "VITM 2027",
    "2027-06-13",
    "2027-06-16",
    "Ystad, Sweden",
    "Nordic",
    "model",
    "https://vitm2027prelim.pages.dev/",
    "In-silico trials and virtual patients",
    src="secondary",
)
ev(
    "International Conference on Cerebral Vascular Biology",
    "CVB 2027",
    "2027-06-20",
    "2027-06-23",
    "London, UK",
    "Europe",
    "neuro",
    "https://www.ibbsoc.org/events-calendar/june-20-23-2027-16th-international-conference-on-cerebral-vascular-biology-london-uk",
    "Brain barriers, the neurovascular unit and clearance",
    src="secondary",
)
ev(
    "Metabolomics Society Conference",
    "Metabolomics 2027",
    "2027-06-20",
    "2027-06-24",
    "Daegu, South Korea",
    "Other",
    "data",
    "https://metabolomicssociety.org/event/metabolomics-2027/",
    "Analysis and fusion of metabolomics data",
)
ev(
    "European Neurotech Leaders Forum",
    "",
    "2027-06-21",
    "2027-06-22",
    "Leuven, Belgium",
    "Europe",
    "innov",
    "https://neurotechreports.com/leadersforum/",
    "European neurotech companies and investors",
)
ev(
    "HLTH Europe",
    "",
    "2027-06-21",
    "2027-06-24",
    "Amsterdam, Netherlands",
    "Europe",
    "innov",
    "https://hlth.com/events/europe/",
    "Health-technology innovation and investors",
)
ev(
    "Organization for Human Brain Mapping",
    "OHBM 2027",
    "2027-06-26",
    "2027-06-30",
    "Toronto, Canada",
    "NA",
    "neuro",
    "https://humanbrainmapping.org/ohbm-2027/",
    "Neuroimaging and neural data",
    deadlines=[("2026-12-14", "Abstracts")],
)
ev(
    "Coupled Problems in Science and Engineering",
    "COUPLED 2027",
    "2027-06-27",
    "2027-06-30",
    "Palma de Mallorca, Spain",
    "Europe",
    "model",
    "https://coupled2027.cimne.com/",
    "Multiphysics, fluid–structure interaction and poroelasticity",
    deadlines=[("2026-12-07", "Abstracts")],
)
ev(
    "Summer Biomechanics, Bioengineering and Biotransport Conference",
    "SB3C 2027",
    "2027-06-27",
    "2027-06-30",
    "Fort Lauderdale, USA",
    "NA",
    "model",
    "https://event.asme.org/SBC",
    "Cardiovascular and cerebrovascular mechanics and biotransport",
    deadlines=[("2027-01-22", "Abstracts")],
)
ev(
    "Society for Mathematical Biology Annual Meeting",
    "SMB 2027",
    "2027-06-27",
    "2027-07-02",
    "San Diego, USA",
    "NA",
    "model",
    "https://smb.org/2027annualconf",
    "Mathematical modelling of physiology and the brain",
)
ev(
    "Information Processing in Medical Imaging",
    "IPMI 2027",
    "2027-06-27",
    "2027-07-02",
    "Orford, Canada",
    "NA",
    "data",
    "https://2027.ipmi-conf.org/",
    "Mathematical medical image analysis",
    deadlines=[("2026-12-07", "Abstracts"), ("2026-12-14", "Full papers")],
)
ev(
    "IEEE Statistical Signal Processing Workshop",
    "SSP 2027",
    "2027-06-28",
    "2027-07-01",
    "Annecy, France",
    "Europe",
    "data",
    "https://ssp27.ieeesps.org/",
    "Statistical and graph signal processing",
    deadlines=[("2026-12-07", "Special sessions"), ("2027-02-07", "Papers")],
)
ev(
    "FEniCS Conference",
    "FEniCS 2027",
    "2027-06-30",
    "2027-07-02",
    "Berlin, Germany",
    "Europe",
    "model",
    "https://fenicsproject.org/fenics-2027",
    "The finite element software at the core of the centre's models",
    note="Abstract deadline early 2027",
)

# July 2027
ev(
    "Physiology in Focus, with the Scandinavian Physiological Society",
    "",
    "2027-07-01",
    "2027-07-04",
    "Stockholm, Sweden",
    "Nordic",
    "model",
    "https://www.physoc.org/",
    "Physiology, with Nordic physiologists",
    src="secondary",
)
ev(
    "Congress of the European Society of Biomechanics",
    "ESB 2027",
    "2027-07-04",
    "2027-07-07",
    "Berlin, Germany",
    "Europe",
    "model",
    "https://esbiomech2027.org/",
    "Brain and cardiovascular biomechanics; ESB has a working group on brain fluid transport",
    deadlines=[("2026-11-30", "Perspective talks"), ("2027-01-31", "Abstracts")],
)
ev(
    "Artificial Intelligence in Medicine",
    "AIME 2027",
    "2027-07-05",
    "2027-07-08",
    "Amsterdam, Netherlands",
    "Europe",
    "data",
    "https://aime27.aimedicine.info/",
    "AI for clinical and health data",
    note="Papers due about 31 January",
)
ev(
    "Computational Neuroscience Meeting",
    "CNS*2027",
    "2027-07-10",
    "2027-07-14",
    "Gran Canaria, Spain",
    "Europe",
    "neuro",
    "https://www.cnsorg.org/cns-2027",
    "The main computational neuroscience meeting",
)
ev(
    "IEEE Engineering in Medicine and Biology Conference",
    "EMBC 2027",
    "2027-07-11",
    "2027-07-15",
    "Singapore",
    "Other",
    "neuro",
    "https://embc.embs.org/2027/",
    "Biomedical and neural engineering, physiological modelling",
    deadlines=[
        ("2027-01-24", "Full papers and minisymposia"),
        ("2027-04-23", "One-page posters"),
    ],
)
ev(
    "International Congress on Industrial and Applied Mathematics",
    "ICIAM 2027",
    "2027-07-12",
    "2027-07-16",
    "The Hague, Netherlands",
    "Europe",
    "model",
    "https://iciam2027.org/",
    "Applied mathematics, numerical methods and biomedical minisymposia",
    deadlines=[("2026-12-07", "Minisymposia and abstracts")],
)
ev(
    "Medical Imaging with Deep Learning",
    "MIDL 2027",
    "2027-07-14",
    "2027-07-16",
    "Porto, Portugal",
    "Europe",
    "data",
    "https://2027.midl.io/",
    "Deep learning for medical imaging",
    deadlines=[("2026-12-11", "Full papers")],
)
ev(
    "Alzheimer's Association International Conference",
    "AAIC 2027",
    "2027-07-18",
    "2027-07-21",
    "Chicago, USA, and online",
    "NA",
    "neuro",
    "https://aaic.alz.org/",
    "Alzheimer's and dementia research",
    deadlines=[("2027-01-11", "Abstracts")],
)
ev(
    "US National Congress on Computational Mechanics",
    "USNCCM19",
    "2027-07-25",
    "2027-07-29",
    "Pasadena, USA",
    "NA",
    "model",
    "https://usnccm19.usacm.org/",
    "Computational mechanics, with a track on biological and medical systems",
    deadlines=[("2027-01-15", "Abstracts")],
)
ev(
    "Cognitive Computational Neuroscience",
    "CCN 2027",
    "2027-07-26",
    "2027-07-29",
    "Edinburgh, UK",
    "Europe",
    "neuro",
    "https://www.ccneuro.org/",
    "Brain-inspired AI and computational neuroscience",
    deadlines=[("2027-02-04", "Full papers"), ("2027-04-01", "Extended abstracts")],
)
ev(
    "International Conference on Machine Learning",
    "ICML 2027",
    "2027-07-31",
    "2027-08-06",
    "Rio de Janeiro, Brazil",
    "Other",
    "data",
    "https://icml.cc/Conferences/2027/Dates",
    "Machine learning",
    deadlines=[("2027-01-14", "Abstracts"), ("2027-01-22", "Full papers")],
)

# August - September 2027
ev(
    "European Conference on Numerical Mathematics and Advanced Applications",
    "ENUMATH 2027",
    "2027-08-30",
    "2027-09-03",
    "Padova, Italy",
    "Europe",
    "model",
    "https://www.enumath2027.eu/",
    "Numerical analysis, finite elements, multiscale and multiphysics",
    deadlines=[("2027-01-31", "Minisymposia"), ("2027-04-02", "Abstracts")],
)
ev(
    "European Signal Processing Conference",
    "EUSIPCO 2027",
    "2027-08-30",
    "2027-09-03",
    "Darmstadt, Germany",
    "Europe",
    "data",
    "https://eusipco2027.de/",
    "The main European signal processing conference",
    deadlines=[("2026-12-01", "Special sessions"), ("2027-02-06", "Papers")],
)
ev(
    "European Conference on Machine Learning and Data Mining",
    "ECML PKDD 2027",
    "2027-08-30",
    "2027-09-03",
    "Eindhoven, Netherlands",
    "Europe",
    "data",
    "https://ecmlpkdd.org/2027/",
    "European machine learning and data mining",
)
ev(
    "International Conference on Computational Bioengineering",
    "ICCB 2027",
    "2027-09-01",
    "2027-09-03",
    "Lyon, France",
    "Europe",
    "model",
    "https://iccb2027.org/",
    "Cardiovascular engineering, digital twins and multiscale biomechanics",
    deadlines=[("2026-12-05", "Minisymposia"), ("2027-02-28", "Abstracts")],
)
ev(
    "IEEE/EMBS Conference on Neural Engineering",
    "NER 2027",
    "2027-09-07",
    "2027-09-10",
    "Milan, Italy",
    "Europe",
    "neuro",
    "https://neuro.embs.org/",
    "Neural engineering and neural interfaces",
    deadlines=[("2027-03-15", "Papers"), ("2027-06-02", "One-page abstracts")],
)
ev(
    "IEEE Machine Learning for Signal Processing",
    "MLSP 2027",
    "2027-09-13",
    "2027-09-16",
    "Uppsala, Sweden",
    "Nordic",
    "data",
    "https://2027.ieeemlsp.org/",
    "Machine learning for signal processing, in the Nordics",
)
ev(
    "Bernstein Conference",
    "",
    "2027-09-15",
    "2027-09-18",
    "Lausanne, Switzerland",
    "Europe",
    "neuro",
    "https://bernstein-network.de/bernstein-conference/past-future-bernstein-conferences/",
    "Computational neuroscience",
)
ev(
    "Medical Image Computing and Computer Assisted Intervention",
    "MICCAI 2027",
    "2027-09-27",
    "2027-10-01",
    "Auckland, New Zealand",
    "Other",
    "data",
    "https://conferences.miccai.org/2027/en/default.asp",
    "Image-based patient-specific modelling; a workshop on computational biomechanics",
    note="Some pages give 26 September",
)
ev(
    "Nordic Life Science Days",
    "NLSDays 2027",
    "2027-09-29",
    "2027-09-30",
    "Copenhagen, Denmark",
    "Nordic",
    "innov",
    "https://www.nlsdays.com/",
    "Nordic life-science partnering",
)

# October - December 2027
ev(
    "ESMRMB Congress",
    "ESMRMB 2027",
    "2027-10-13",
    "2027-10-16",
    "Florence, Italy",
    "Europe",
    "data",
    "https://www.esmrmb.org/congress/upcoming-congress/",
    "European MRI methods",
)
ev(
    "European Congress of Clinical Neurophysiology",
    "ECCN 2027",
    "2027-10-19",
    "2027-10-22",
    "Málaga, Spain",
    "Europe",
    "neuro",
    "https://eccn.ifcn.info/",
    "EEG, brain stimulation and neurophysiology",
    deadlines=[("2027-04-01", "Abstracts (open from 1 February)")],
)
ev(
    "Society for Neuroscience annual meeting",
    "SfN 2027",
    "2027-10-23",
    "2027-10-27",
    "Chicago, USA",
    "NA",
    "neuro",
    "https://www.sfn.org/meetings/past-and-future-sfn-meetings",
    "The largest neuroscience meeting",
)
ev(
    "BIO-Europe",
    "",
    "2027-10-25",
    "2027-10-27",
    "Stockholm, Sweden",
    "Nordic",
    "innov",
    "https://informaconnect.com/bioeurope/",
    "Large European biopharma and medtech partnering event",
)
ev(
    "AI and Computational Methods in Applied Science",
    "AICOMAS 2027",
    "2027-11-09",
    "2027-11-12",
    "Athens, Greece",
    "Europe",
    "model",
    "https://aicomas2027.org/",
    "Scientific machine learning and digital twins, with a biomedical track",
    deadlines=[("2026-11-30", "Minisymposia"), ("2027-02-14", "Abstracts")],
)
ev(
    "International Conference on Biomedical Technology",
    "ICBT 2027",
    "2027-11-29",
    "2027-12-01",
    "Hannover, Germany",
    "Europe",
    "model",
    "https://icbt-hannover.com/",
    "Organ-system modelling and patient-specific decision models",
)

# Dates not yet announced
ev(
    "Hydrocephalus Society World Congress",
    "Hydrocephalus 2027",
    None,
    None,
    "Baltimore, USA",
    "NA",
    "neuro",
    "https://ishcsf.com/2027-baltimore-md-usa/",
    "Hydrocephalus and CSF dynamics",
    when="2027",
)
ev(
    "NORA Annual Conference",
    "",
    None,
    None,
    "Norway",
    "Nordic",
    "data",
    "https://www.nora.ai/events/",
    "Norwegian AI research",
    when="Usually early June",
)
ev(
    "Graph Signal Processing Workshop",
    "GSP 2027",
    None,
    None,
    "",
    "Europe",
    "data",
    "https://gspworkshop.org/",
    "Graph signal processing",
    when="Usually June",
)
ev(
    "Oslo Innovation Week",
    "",
    None,
    None,
    "Oslo, Norway",
    "Nordic",
    "innov",
    "https://oiw.no/",
    "Oslo's innovation and start-up week",
    when="Usually October",
)
ev(
    "EIC Summit",
    "",
    None,
    None,
    "Brussels, Belgium",
    "Europe",
    "innov",
    "https://eic.ec.europa.eu/events_en",
    "The European Innovation Council's meeting for funded projects and companies",
    when="Usually June",
)
ev(
    "Neurotech Leaders Forum",
    "",
    None,
    None,
    "San Francisco, USA",
    "NA",
    "innov",
    "https://neurotechreports.com/leadersforum/",
    "US neurotech companies and investors",
    when="Usually November",
)
ev(
    "DNB Nordic Healthcare Conference",
    "",
    None,
    None,
    "Oslo, Norway",
    "Nordic",
    "innov",
    "https://www.dnb.no/en/business/events/healthcare-conference",
    "Nordic health-care companies and investors",
    when="Usually November",
)

# Looking ahead: 2028
AHEAD = [
    (
        "INS World Congress",
        "21–25 May 2028",
        "Dublin, Ireland",
        "https://www.neuromodulation.com/",
    ),
    ("FENS Forum 2028", "8–12 Jul 2028", "Glasgow, UK", "https://www.fens.org/"),
    ("ECCOMAS Congress 2028", "25–30 Jul 2028", "Milan, Italy", "https://eccomas.org/"),
    (
        "SIAM Conference on Uncertainty Quantification (UQ28)",
        "7–10 Aug 2028",
        "Minneapolis, USA",
        "https://www.siam.org/",
    ),
    ("VPH Conference", "2028", "", "https://www.vph-institute.org/"),
    ("SIAM Conference on the Life Sciences", "2028", "", "https://www.siam.org/"),
    (
        "Gordon Research Conference: Barriers of the CNS",
        "2028",
        "",
        "https://www.grc.org/",
    ),
]
