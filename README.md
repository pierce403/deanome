# Deanome

This is my 23andMe raw genotype export. I’m sharing it so anyone can explore the data, check an interpretation against the original call, or reuse it under [CC0 1.0 Universal](LICENSE). The file records selected positions across my chromosomes. A whole-genome sequence would cover much more.

**What can it tell me about coffee?** I have two A copies at a marker in the enzyme that clears caffeine. In the original experiment, AA smokers broke caffeine down faster on average. Among nonsmokers, researchers found no significant difference by genotype. I also have a separate receptor marker associated with caffeine disturbing sleep. Those findings can coexist. Neither gives me a personal caffeine limit, half-life, or bedtime cutoff. [Metabolism study](https://pubmed.ncbi.nlm.nih.gov/10233211/) · [Sleep study](https://pubmed.ncbi.nlm.nih.gov/17329997/)

## What’s in the repo

- [deanome.txt](deanome.txt) contains **963,049 marker records**, including 937,216 with a call and 25,833 marked `--`. Each row gives a marker ID, chromosome, position on human reference build 37, and my call on the reference’s plus strand. The export is dated March 25, 2025.
- [NOTES.md](NOTES.md) is the research notebook. It explains the experiments, how large the reported differences were, where studies disagree, and how to look up other markers.
- [data/](data/) contains downloadable, compressed tables covering the raw markers and their matches in public reference databases. The notebook gives the sources, matching rules, and search examples.

## 50 observations from my calls

The observations below range from coffee and cilantro to the proteins on my red blood cells. Each entry includes my actual call and a source. Some variants change a protein directly. Others shifted an average slightly in a particular group of volunteers. The measured trait, study population, and size of that shift matter when reading either kind of result.

### Coffee, food, and drink

| # | Trait and marker | What my call suggests |
|---:|---|---|
| 1 | **Caffeine metabolism**<br>CYP1A2 `rs762551 AA` | After a 100 mg caffeine dose, smokers with AA showed higher enzyme activity than smokers carrying C. Among 185 nonsmokers, the study found no significant genotype difference. AA alone gives no personal caffeine half-life or tolerance estimate. [Sachse et al.](https://pubmed.ncbi.nlm.nih.gov/10233211/) |
| 2 | **Caffeine and sleep**<br>ADORA2A `rs5751876 CC` | CC was more frequent among volunteers who described themselves as sensitive to caffeine’s effects on sleep. This study measured how sleep responded to caffeine. [Rétey et al.](https://pubmed.ncbi.nlm.nih.gov/17329997/) |
| 3 | **Cups of coffee**<br>CYP1A1/CYP1A2 region `rs2472297 CT` | One T copy matches the allele linked to roughly 0.2 more cups per day per copy in coffee drinkers. That fraction of a cup is a difference between groups. [Sulem et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3080612/) |
| 4 | **Caffeine from drinks**<br>Near AHR `rs4410790 CT` | In a Costa Rican study, the C allele was more common among people reporting over 400 mg of caffeine per day than among those reporting under 100 mg. This file has one C copy. [Josse et al.](https://pubmed.ncbi.nlm.nih.gov/22854411/) |
| 5 | **Adult milk digestion**<br>MCM6/LCT `rs4988235 AA` | Both A calls correspond to −13910*T on the opposite strand, the well-established European lactase-persistence allele. Keeping the lactase enzyme active in adulthood helps digest the sugar in milk. [UCSC Genome Browser](https://mgc.ucsc.edu/training/education/lactase.html) |
| 6 | **Alcohol flushing**<br>ALDH2 `rs671 GG` | Both copies encode the usual glutamate at this enzyme site. The A variant that reduces acetaldehyde breakdown and commonly triggers flushing after alcohol is absent here. Many factors influence an individual’s response to alcohol. [Millwood et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497989/) |
| 7 | **Sugar intake**<br>FGF21 `rs838133 GG` | In a Swedish dietary study, A tracked slightly higher added-sugar intake. This file has two copies of the other allele, G. The observation concerns reported eating habits across participants. [Janzi et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8622171/) |
| 8 | **Carrot pigments**<br>Near BCO1 `rs6564851 GT` | One G copy matches the allele linked to higher circulating beta-carotene and lower lutein in three cohorts. These pigments can move in opposite directions at the same marker. [Ferrucci et al.](https://pubmed.ncbi.nlm.nih.gov/19185284/) |
| 9 | **Processing dietary fats**<br>FADS1 `rs174547 TT` | Across studies, TT participants averaged more arachidonic acid and less of its precursor linoleic acid than C carriers. Both are omega-6 fats. [Meta-analysis](https://pubmed.ncbi.nlm.nih.gov/33331250/) |
| 10 | **Vitamin B12 in blood**<br>FUT2 `rs602662 GG` | In the Danish Inter99 cohort, each G copy was linked to about 10% lower serum B12 on average. This marker cannot give a personal B12 concentration. [Allin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5374184/) |

### Taste, smell, and other senses

| # | Trait and marker | What my call suggests |
|---:|---|---|
| 11 | **Cilantro’s soapy note**<br>Olfactory receptor region `rs7107418 AG` | One G copy matches the proxy allele that tracked lower odds of reporting a soapy taste in the original study. Researchers used it to track a nearby marker, rs72921001, whose A allele had a modest effect. [Eriksson et al., Table 3](https://ai.stanford.edu/~chuongdo/papers/cilantro.pdf) |
| 12 | **Smelling asparagus after a meal**<br>Near OR2M7 `rs4481887 AG` | In a blinded smell test, carriers of A more reliably recognized urine collected after eating asparagus. The experiment distinguished detecting the smell from producing it. [Pelchat et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3002398/) |
| 13 | **Tonic-water bitterness**<br>TAS2R19 region `rs10772420 AG` | One A copy matches the allele associated with stronger perceived quinine bitterness in both the original and replication samples. Quinine is the bitter ingredient in tonic water. [Reed et al.](https://doi.org/10.1093/hmg/ddq324) |
| 14 | **Bitter taste strips**<br>TAS2R38 `rs713598 CG`, `rs1726866 AG`, `rs10246939 CT` | Each of the three receptor sites has two different letters. The calls fit one common taster (PAV) and one common low-sensitivity (AVI) version, though the export does not say which letters share a chromosome. People with that combination varied widely in how bitter PTC strips tasted. [Bufe et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC1400547/) |
| 15 | **Tasting dissolved sugar**<br>TAS1R3 `rs35744813 CC` | C was the allele associated with greater sensitivity when volunteers ranked sugar solutions by concentration in a small taste study. Ability to distinguish sugar concentrations is a separate question from how sweet people like their drinks. [Fushan et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2742917/) |
| 16 | **The taste of denatonium**<br>Near TAS2R4 `rs10261515 GG` | Both copies match the G allele linked to slightly weaker perceived bitterness of denatonium benzoate in a taste study. The marker accounted for under 1% of the differences in ratings. [Hwang et al.](https://pubmed.ncbi.nlm.nih.gov/30223776/) |
| 17 | **Violet aroma**<br>OR5A1 `rs6591536 AA` | β-ionone gives violets part of their scent. In a Malagasy smell test, 95% of tested AA participants had reduced sensitivity to this particular molecule. [Smell study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8615941/) |
| 18 | **Sunlight sneezing**<br>Near ZEB2 `rs10427255 TT` | In one survey, 27.6% of TT respondents and 40.1% of CC respondents reported sneezing in bright light. A Chinese cohort found the opposite allele direction. [Original survey](https://doi.org/10.1371/journal.pgen.1000993), [Chinese study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6428856/) |
| 19 | **Car sickness**<br>Near GPR26 `rs705145 AC` | One C copy. Each C corresponded to about 0.05 points less reported car sickness on a 0–3 scale. [Hromatka et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4383869/) |
| 20 | **Mosquitoes**<br>Between ACSL6 and IL3 `rs1858074 AA` | People with AA reported being favored by mosquitoes more often than G carriers did. The survey measured people's impressions of bites. [Jones et al., Table 4](https://doi.org/10.1093/hmg/ddx036) |

### Pigment, hair, and visible features

| # | Trait and marker | What my call suggests |
|---:|---|---|
| 21 | **Iris color**<br>HERC2 `rs12913832 GG` | GG strongly favors blue eyes in European-ancestry cohorts. This DNA switch regulates nearby OCA2, which affects the amount of pigment in the iris. Other loci help explain why some people with GG have darker eyes. [Canadian cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC13153352/) |
| 22 | **Patterns on the iris**<br>Near SEMA3A `rs10235789 CC` | The small openings visible on the surface of an iris are called crypts. In the study's European sample, CC participants had about 2.2 times the odds of a higher crypt grade than TT participants. [Iris photograph study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4736923/) |
| 23 | **Freckles**<br>IRF4 `rs12203592 CT` | The T allele occurs once here. It was associated with freckling in an Icelandic cohort and changes how a pigment-cell enhancer works. [Praetorius et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3873608/) |
| 24 | **Pigment and the golden zebrafish**<br>SLC24A5 `rs1426654 AA` | Both copies carry the allele associated with lighter average skin pigmentation in admixed populations. Researchers identified this gene by investigating a pale zebrafish strain. [Lamason et al.](https://pubmed.ncbi.nlm.nih.gov/16357253/) |
| 25 | **A hair follicle enhancer**<br>KITLG `rs12821256 TT` | The blond-associated C allele at this site is absent. Experiments showed that the variant changes how strongly an enhancer works in hair follicles. Many other variants influence hair color. [Functional study](https://doi.org/10.1038/ng.2991), [forward-strand annotation](https://www.ncbi.nlm.nih.gov/clinvar/RCV000013659/) |
| 26 | **Red hair variants**<br>MC1R `rs1805007 CC`, `rs1805008 CC` | Neither site carries the T allele responsible for two well-studied red-hair-associated substitutions, R151C and R160W. Other MC1R variants can also influence red pigmentation. [MC1R study](https://doi.org/10.1093/hmg/ddz018) |
| 27 | **Hair curl**<br>WNT10A `rs7349332 CT` | Each T copy corresponded to a modest shift toward curlier hair on a survey scale. People in each genotype group reported a range of hair textures. [Eriksson et al., table 7](https://doi.org/10.1371/journal.pgen.1000993) |
| 28 | **Ridges behind the front teeth**<br>EDAR `rs3827760 AA` | The export lacks the derived G allele that tracked with more pronounced ridges on the backs of upper incisors in two Japanese samples. Its absence leaves actual tooth shape open. [Kimura et al.](https://pubmed.ncbi.nlm.nih.gov/19804850/) |
| 29 | **A fold of the outer ear**<br>Intergenic `rs17023457 CT` | This site was associated with folding of the antihelix, the curved ridge inside the outer rim. In a lab assay a protein bound the T sequence, while the C sequence showed no detectable binding. This export has one of each. [Adhikari et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4491814/) |
| 30 | **Earwax texture**<br>ABCC11 `rs17822931 CC` | Wet earwax is the strong expectation. The paper reports GG on the gene's opposite strand, equivalent to CC in this export. [Yoshiura et al.](https://doi.org/10.1038/ng1733) |
| 31 | **Underarm odor chemistry**<br>ABCC11 `rs17822931 CC` | Both copies carry the version of the transporter that moves odor precursors into underarm sweat. Skin bacteria turn some precursors into odorants. A genotype cannot measure how someone smells. [Martin et al.](https://pubmed.ncbi.nlm.nih.gov/19710689/) |
| 32 | **Scalp hair whorl**<br>Near ARL4A `rs246829 CC` | Two Chinese cohorts linked this site to whorl direction at the crown. The paper’s figure and allele table label the effect differently, so my CC call leaves the direction unresolved. [Hair whorl study](https://pubmed.ncbi.nlm.nih.gov/37565938/) |
| 33 | **Permanent teeth**<br>ADK `rs7924176 GG` | Both copies carry the allele associated with later eruption. Researchers counted how many permanent teeth children had at a given age. [Geller et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3169538/) |
| 34 | **Shape of the cornea**<br>RSPO1 `rs4074961 CC` | C tracked a slightly steeper cornea. The average difference per allele was about 0.02 mm in radius. An eye exam would be needed to know my curvature or prescription. [Corneal curvature study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081241/) |

### Muscle, growth, and the body clock

| # | Trait and marker | What my call suggests |
|---:|---|---|
| 35 | **Fast-twitch muscle**<br>ACTN3 `rs1815739 TT` | Both copies carry the R577X stop variant. People with this common genotype generally make no alpha-actinin-3 in fast-twitch muscle fibers. [North et al.](https://pubmed.ncbi.nlm.nih.gov/10192379/) |
| 36 | **Muscle heat production**<br>ACTN3 `rs1815739 TT` | In a cold-water study of 42 men, 69% with this 577XX genotype and 30% with 577RR maintained core temperature above the study cutoff for the full exposure. This small experiment cannot establish personal cold tolerance. [Wyckelsma et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8008486/) |
| 37 | **Body clock**<br>PER2 `rs35333999 CT` | One T copy. Carriers favored later schedules on average and showed an 11–12 minute longer internal cycle in a small lab study. [Chang et al.](https://pubmed.ncbi.nlm.nih.gov/30926824/) |
| 38 | **Finger proportions**<br>LIN28B `rs314277 AC` | One A copy. Children carrying A had a slightly longer index finger relative to their ring finger on average. [Medland et al.](https://pubmed.ncbi.nlm.nih.gov/20303062/) |
| 39 | **Adult height**<br>HMGA2 `rs1042725 CC` | Two copies of C. Each C corresponded to about 0.4 cm greater adult height in replication cohorts. [Weedon et al.](https://pubmed.ncbi.nlm.nih.gov/17767157/) |
| 40 | **Birth weight**<br>Near CCNL1 and LEKR1 `rs900400 CT` | One C copy. In European birth cohorts, babies carrying C weighed a few tens of grams less on average per copy. [Freathy et al.](https://pubmed.ncbi.nlm.nih.gov/20372150/) |
| 41 | **Hand preference**<br>TUBB region `rs3132584 GG` | I have the comparison genotype in a study where each T was associated with about 5% lower odds of left-handedness. Even across 1.7 million people the effect of this one marker was small. [Cuellar-Partida et al.](https://pubmed.ncbi.nlm.nih.gov/32989287/) |

### Blood, cells, and enzymes

| # | Trait and marker | What my call suggests |
|---:|---|---|
| 42 | **ABO sugar antigens**<br>ABO `rs8176719 DD` | Two deletion calls fit the common O/O genotype. Blood group O usually leaves the H sugar on red cells without the extra A or B sugar. Clinical blood typing requires a separate test. [UK Biobank method](https://biobank.ndph.ox.ac.uk/ukb/field.cgi?id=23165), [ABO biology](https://www.ncbi.nlm.nih.gov/books/NBK2267/) |
| 43 | **Blood group sugars in saliva**<br>FUT2 `rs601338 GG` | Both copies retain G at a common secretor switch. This is consistent with a secretor who makes blood group H antigen in saliva, although other FUT2 variants also matter. [Soejima and Koda](https://pubmed.ncbi.nlm.nih.gov/33667483/) |
| 44 | **Duffy blood group**<br>ACKR1 `rs12075 AA`, `rs2814778 TT` | This combination matches the usual Fyᵇ form of a chemokine receptor expressed on red blood cells. Duffy is a separate blood group system from ABO. [Duffy molecular genetics](https://pmc.ncbi.nlm.nih.gov/articles/PMC5770319/) |
| 45 | **Kidd blood group**<br>SLC14A1 `rs1058396 AG` | I carry one of each common allele at the site distinguishing Jkᵃ and Jkᵇ. The protein carrying these antigens transports urea across red cell membranes. [Allele table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7590766/) · [Kidd biology](https://www.ncbi.nlm.nih.gov/books/NBK2272/) |
| 46 | **Colton blood group**<br>AQP1 `rs28362692 CC` | Both calls encode alanine at position 45 of aquaporin-1, the water channel that carries Colton antigens. Alanine is associated with the common Coᵃ form. [Colton variant](https://www.ncbi.nlm.nih.gov/clinvar/RCV000019424.2/) · [AQP1](https://www.ncbi.nlm.nih.gov/gene/358) |
| 47 | **Chromosome ends**<br>TERT `rs2736100 CC` | Two copies of the allele linked to longer average telomeres in white blood cells. The array did not measure the length of those protective DNA repeats. [Codd et al.](https://pubmed.ncbi.nlm.nih.gov/23535734/), [allele table](https://academic.oup.com/hmg/article/24/18/5356/688710) |
| 48 | **Calcium sensing**<br>CASR `rs1801725 GT` | One T copy. Across study cohorts, each T corresponded to about 0.019 mmol/L higher circulating calcium. [Kapur et al.](https://doi.org/10.1371/journal.pgen.1001035) |
| 49 | **Carrying iron in blood**<br>TF `rs3811647 AG` | One copy of each allele at a marker for transferrin, the blood's iron transport protein. In a Gambian cohort, AA participants averaged 21% more transferrin than GG participants. [Healthy Gambian cohort](https://pubmed.ncbi.nlm.nih.gov/33850216/) |
| 50 | **Enzyme activity**<br>COMT `rs4680 GG` | This encodes Val/Val at position 158 of the membrane-bound enzyme. Val showed higher activity than Met in human brain tissue assays. [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/15457404/), [allele mapping](https://www.clinpgx.org/rsid/rs4680) |
