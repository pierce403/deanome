# Deanome field notes

I wanted to know what my raw DNA file can say about something as ordinary as a cup of coffee. That question turns out to have several answers. Studies of caffeine clearance, sleep after a dose, and how much coffee people choose to drink all measured different things. This notebook follows those distinctions across the rest of the export. The short version is in the [50 observations in the README](README.md#50-observations-from-my-calls).

[Coffee, milk, and alcohol](#coffee-milk-and-alcohol) · [Food and smell](#what-food-tastes-and-smells-like) · [Pigmentation and visible features](#pigmentation-and-visible-features) · [Muscle, sleep, and growth](#muscle-sleep-and-everyday-experiences) · [Blood group chemistry](#blood-group-chemistry) · [Searching the full maps](#searching-the-full-maps)

## What was measured

The source is a 23andMe genotype export dated March 25, 2025. It lists letters at selected locations on human reference assembly GRCh37. A line such as `rs762551  15  75041917  AA` means the assay reported A on both copies at that position. The marker identifier lets a reader find the same site in a paper whose coordinates use another assembly. For a letter-by-letter comparison, the assembly, position, strand, and allele definition still matter. [Raw file](deanome.txt) · [23andMe's guide to the download](https://support.23andme.org/hc/en-us/articles/42965156401687-Accessing-Your-Raw-Genetic-Data)

| Count from this export | What it counts |
|---:|---|
| 963,049 | Marker IDs across chromosomes 1–22, X, Y, and mitochondrial DNA |
| 960,003 | Distinct chromosome-and-position pairs. Different marker IDs sometimes refer to the same position. |
| 937,216 | Markers with a reported call, or 97.32% of the panel |
| 25,833 | Explicit no-calls, written `--`. The platform attempted these sites and reported no genotype. |
| 949,902 | IDs beginning with `rs`, the public dbSNP naming convention |
| 13,147 | IDs beginning with `i`, internal probe identifiers. These still have coordinates. |
| 267,833 / 906,907 | Heterozygous calls among two-letter A/C/G/T calls on chromosomes 1–22. This fraction describes the array's particular choice of markers. |
| 3,930 | Mitochondrial markers, including 3,806 with a call. The file reports one allele per called marker and gives no allele fractions. |

The genotype is unphased. If a site reads `AG`, it gives the two alleles without identifying the parent of origin. At several nearby sites it usually leaves open which letters sit together on the same chromosome. Single-letter calls occur in parts of X, Y, and mitochondrial DNA. The letters `I` and `D` mean insertion and deletion relative to the probe definition. Two deletion calls, `DD`, are distinct from the missing call `--`. [23andMe raw-data documentation](https://customercare.23andme.com/hc/en-us/articles/212196868)

## Reading the evidence

**A molecular consequence** can be compelling even when the everyday trait is uncertain. Two stop alleles at ACTN3 give a specific expectation about one muscle protein. Predicting how fast I run would require vastly more information. An **association** says people with a particular allele differed on average in a specified study. The number is most useful when the authors say what they measured, in whom, and on what scale. Odds and percentages are different quantities. A 20% reduction in odds does not subtract 20 percentage points from a probability.

A **proxy** is a different marker that often travels with the studied allele. The cilantro entry gives the actual proxy ID and describes the evidence connecting it to the lead marker. Alleles can travel together at different frequencies in different populations. A person's experiences and laboratory measurements would supply evidence the array cannot. Clinical decisions require clinical measurements and confirmation of relevant variants. [GWAS Catalog guidance](https://www.ebi.ac.uk/gwas/docs/faq/) · [Study of clinical confirmation of consumer raw results](https://pubmed.ncbi.nlm.nih.gov/29565420/)

## Coffee, milk, and alcohol

### Caffeine clearance · CYP1A2 · `rs762551 AA`

**I may clear caffeine faster under conditions that induce CYP1A2, such as smoking. My AA result alone can't tell me whether I'm a fast metabolizer.** CYP1A2 is the liver enzyme that does much of the work of breaking down caffeine. In a challenge study, 51 smokers and 185 nonsmokers received 100 mg of caffeine. Among smokers, AA carriers showed roughly 1.6 times the enzyme activity of the other genotypes, estimated from caffeine and a breakdown product. Among nonsmokers the researchers found no significant difference, and the two groups used different assays. A personal caffeine half-life in hours would require measurements over time. [Sachse et al., 1999](https://pubmed.ncbi.nlm.nih.gov/10233211/)

### Sleep after coffee · ADORA2A · `rs5751876 CC`

**My CC result suggests my sleep may be more sensitive to caffeine.** Caffeine acts on adenosine receptors in the brain. A study found CC more often among volunteers who described their sleep as sensitive to caffeine. The researchers also measured electrical activity during sleep and found that the pattern after caffeine differed by genotype. The experiment cannot specify whether an espresso at a particular hour will keep me awake. Clearance and sensitivity concern different steps between drinking the espresso and falling asleep. [Rétey et al., 2007](https://pubmed.ncbi.nlm.nih.gov/17329997/)

### Coffee consumption · CYP1A1/CYP1A2 region · `rs2472297 CT`

**If I drink coffee regularly, this marker points to a slightly higher daily intake on average.** Coffee drinkers in cohorts including Iceland, the Netherlands, and Denmark reported about 0.2 additional cups a day per copy of T. I carry one T. The researchers also checked whether T distinguished people who drank coffee from those who skipped it. In that comparison they found no significant effect. The result describes a small shift in the amount people drank once coffee was already part of their routine. [Sulem et al., 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3080612/)

### Habitual caffeine intake · AHR region · `rs4410790 CT`

**I carry one copy of a second allele associated with reporting heavier caffeine use.** A Costa Rican study measured intake in milligrams of caffeine per day. Comparing the groups at the two ends of the intake distribution, people who reported more than 400 mg per day were more likely to carry C than those reporting under 100 mg. The association also varied with age and smoking. Those study cutoffs describe how researchers grouped participants and give no individualized intake target. [Josse et al., 2012](https://pubmed.ncbi.nlm.nih.gov/22854411/)

### Digestion of milk sugar · MCM6/LCT · `rs4988235 AA`

**I likely still make lactase as an adult and can digest the lactose in milk.** The export’s A is T on the strand used to name the −13910*T lactase-persistence variant. Both copies here carry that T. This site lies in a regulatory region roughly 14,000 DNA letters from the lactase gene. Researchers compared genotypes with biochemical measurements of lactase in Finnish families and participants from four populations. The match was unusually strong. How I feel after any particular serving of dairy is a broader question. [Enattah et al., 2002](https://www.nature.com/articles/ng826z) · [UCSC strand explanation](https://mgc.ucsc.edu/training/education/lactase.html)

### Alcohol flushing · ALDH2 · `rs671 GG`

**I carry zero copies of the common ALDH2 flushing variant.** Alcohol metabolism produces acetaldehyde, and the ALDH2 enzyme helps clear it. The A allele at this site changes a glutamate in the protein to lysine. Biochemical studies linked this substitution to sharply reduced enzyme activity and to the flushing people can experience when acetaldehyde accumulates. Both of my copies encode glutamate at this position. The call cannot establish my response to a drink, my level of impairment, or a safe intake. [Crabb et al., 1989](https://pubmed.ncbi.nlm.nih.gov/2562960/) · [Millwood et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6497989/)

## What food tastes and smells like

### Cilantro’s soapy note · olfactory-receptor region · `rs7107418 AG`

**I may be a little less likely to taste soap in cilantro.** My file contains a marker the original paper used as a proxy. Its G usually traveled with A at the study’s lead marker, rs72921001. Among 14,604 people of European ancestry, each lead-marker A was associated with about 19% lower *odds* of describing cilantro as soapy. That figure describes a relative difference between groups, and the two markers can come apart. I have one G at the proxy. Smelling a soapy note and disliking cilantro were separate survey questions with different effect sizes. [Eriksson et al., 2012, Tables 2–3](https://ai.stanford.edu/~chuongdo/papers/cilantro.pdf)

### Recognizing the asparagus smell · near OR2M7 · `rs4481887 AG`

**I may be able to recognize the odor in urine after asparagus. Whether I produce the odor myself is a separate question.** A smell test separated the person providing the sample from the person smelling it. In the genotype comparison, 15 participants with at least one A tended to identify the post-asparagus samples more accurately than the nine with GG. The marker tracked perception, and the study found no significant association with producing the odor. I carry one A, which places me in the first group. Only a smell test could establish how well I personally distinguish the samples. [Pelchat et al., 2011](https://pmc.ncbi.nlm.nih.gov/articles/PMC3002398/)

### Quinine in tonic water · TAS2R19 region · `rs10772420 AG`

**Quinine in tonic water may taste a little more bitter to me than to someone with two Gs.** Researchers gave volunteers quinine and asked them to rate its bitterness. The A allele, which I carry once, tracked stronger ratings in both the discovery and replication samples. The marker accounted for about 5.8% of variation in the discovery sample. That is appreciable for a single marker and still leaves wide differences between people with AG. Several taste-related genes sit close together here, so the statistical signal does not settle which receptor accounts for the difference. [Reed et al., 2010](https://doi.org/10.1093/hmg/ddq324)

### A bitter taste strip · TAS2R38 · `rs713598 CG`, `rs1726866 AG`, `rs10246939 CT`

**I am likely able to taste PTC, the bitter chemical used on test strips. The intensity is harder to predict.** Three sites help define the PAV and AVI versions of this bitter receptor. The names are the initials of three amino acids in each version. I have two different DNA letters at every site, consistent with PAV on one chromosome and AVI on the other. The chip does not show how those letters are arranged across the two copies. Confirmed PAV/AVI volunteers could detect low concentrations of the taste-strip compound PTC, while their ratings of stronger solutions varied considerably. [Bufe et al., 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1400547/)

### Telling sugar solutions apart · TAS1R3 · `rs35744813 CC`

**I might pick out small differences in the sweetness of sugar solutions relatively well. This is a tentative prediction.** In a study of 144 volunteers, researchers used nine blinded sugar solutions to test how well people could distinguish sucrose concentrations. C at this marker near the sweet receptor gene tracked better discrimination. I have two copies. The study identified two neighboring variants with related effects. A later, larger study raised questions about how well results from small samples carry across populations and sensory tests. I would give this result less weight than the milk-digestion marker. [Fushan et al., 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2742917/) · [Hwang et al., 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6537940/)

### Denatonium bitterness · near TAS2R4 · `rs10261515 GG`

**Denatonium may taste slightly less bitter to me than to people with two As.** Different bitter compounds stimulate different combinations of receptors. In a study of 1,999 members of twin families, G tracked slightly lower bitterness ratings for denatonium benzoate. I have two G copies. The association emerged when researchers analyzed two taste traits together, and the marker explained about 0.93% of the variability in denatonium ratings. The small effect applies to this particular chemical. My quinine marker points in the opposite direction for quinine bitterness. [Hwang et al., 2018](https://pubmed.ncbi.nlm.nih.gov/30223776/)

## What people eat and what turns up in blood

### Added sugar intake · FGF21 · `rs838133 GG`

**My GG call puts me in the group that reported slightly less added sugar in its diet. It tells me little about whether I have a sweet tooth.** Among 22,794 participants in Malmö, Sweden, each A copy corresponded to about 0.15 percentage points more dietary energy from added sugar on average. This study measured the foods people reported eating. It answers a different question from the sugar-solution experiment, which measured what volunteers could taste. The small effect gives a sense of why a food diary would say far more about my eating habits than these two letters. [Janzi et al., 2021](https://pmc.ncbi.nlm.nih.gov/articles/PMC8622171/)

### Pigments from plants · near BCO1 · `rs6564851 GT`

**I carry one allele associated with more beta-carotene and less lutein and zeaxanthin circulating in the blood.** Beta-carotene gives carrots some of their orange color and can serve as a starting material for vitamin A. Researchers discovered this marker in an Italian cohort and examined it in two more cohorts. Across the studies each G copy tracked about 0.26 standard deviations higher circulating beta-carotene. Lutein and zeaxanthin, two other plant pigments, showed associations in the opposite direction. My GT call carries one G. The study measured the pigments themselves, so it leaves my vitamin A level open. [Ferrucci et al., 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2668002/)

### Converting omega-6 fats · FADS1 · `rs174547 TT`

**My TT genotype is associated with more arachidonic acid and less linoleic acid in blood than genotypes with C.** A study of 124 older Japanese adults measured fatty acids in red blood cells and in plasma. Compared with TT participants, those carrying C showed higher levels of linoleic acid and lower levels of arachidonic acid. Linoleic acid is a precursor the body can convert to arachidonic acid, so measuring both offered a clue about that pathway. A meta-analysis found the same general direction. The finding describes a biochemical pattern across groups without supplying my own fatty-acid profile. [Horiguchi et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26869086/) · [Meta-analysis](https://pubmed.ncbi.nlm.nih.gov/33331250/)

### Circulating vitamin B12 · FUT2 · `rs602662 GG`

**My two G copies point toward lower average circulating B12. Whether I have enough B12 is a separate question.** In the Danish Inter99 cohort, each G copy at this marker tracked about 10% lower average serum B12. A separate study examined B12’s two main carrier proteins at another FUT2 marker, rs601338, which is also GG in this file. Its association with total B12 was concentrated in the fraction carried by haptocorrin. The distinction matters because a difference in one circulating pool leaves open how much B12 reaches tissues. These results alone cannot establish a nutritional deficiency. [Allin et al., 2017](https://pmc.ncbi.nlm.nih.gov/articles/PMC5374184/) · [Carrier-protein study](https://pubmed.ncbi.nlm.nih.gov/29040465/)

## Pigmentation and visible features

**I’m likely much less sensitive to beta-ionone, one of the molecules behind the smell of violets.** My call in OR5A1 is `rs6591536 AA`. In Madagascar, 206 volunteers did a blinded detection task with beta-ionone. The researchers found reduced sensitivity in 95% of the AA group using their threshold, while most people with AG or GG detected much lower concentrations. This makes a concrete prediction about one ingredient in the smell of violets. A real flower or perfume contains many other odor molecules I could detect. [Beta-ionone experiment, Figure 2 and Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8615941/)

**I very likely have wet earwax. I also expect to produce the usual underarm odor precursors.** The two Cs at `rs17822931 CC` correspond to two Gs when the ABCC11 gene is read from its coding strand. That detail matters because the original paper describes the dry-earwax form as A on that strand. The same transporter helps supply precursors that skin bacteria turn into underarm odorants. Detecting the precursor in a gland is a different observation from smelling a person. Only the first follows closely from this transporter’s activity. [Earwax genetics](https://doi.org/10.1038/ng1733) · [ABCC11 and odor precursors](https://pubmed.ncbi.nlm.nih.gov/19710689/)

**Blue is the most likely eye color from my HERC2 call. My separate SEMA3A result points toward more pronounced iris crypts.** The HERC2 switch at `rs12913832 GG` influences expression of OCA2. In a Canadian sample of European ancestry, 1,847 of 2,757 GG participants with an eye-color report described their eyes as blue (67%). Color is only one visible feature. Researchers who graded close-up photographs of eyes found that `rs10235789 CC` near SEMA3A had 2.2 times the odds of a higher crypt grade than TT in the European sample. Crypts are small openings in the surface layer of the iris. A photograph could answer both questions directly, and the two markers give different reasons to look. [Eye pigmentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC13153352/) · [Iris crypt study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4736923/)

**This marker points toward lighter skin pigmentation on average.** My `rs1426654 AA` carries the SLC24A5 allele associated with lighter average pigmentation in admixed samples. Researchers first investigated the gene in a zebrafish strain called *golden*. They linked its pigmentation to changes in melanosomes, the structures in which pigment is made. Human variation in skin color draws on many genes and a person's exposure to sunlight. [Lamason et al.](https://pubmed.ncbi.nlm.nih.gov/16357253/)

**I carry a freckling-associated allele, and these hair markers give little basis for calling my hair blond or red.** I carry one T at the IRF4 regulatory marker `rs12203592 CT`. T was associated with freckling, and experiments traced the effect to how a regulatory sequence works in pigment cells. At a different enhancer, `rs12821256 TT` has neither copy of the KITLG allele associated with blond hair. At two MC1R sites, `rs1805007 CC` and `rs1805008 CC` lack the specific R151C and R160W red-hair variants. Taken together, these findings identify particular routes to pigmentation that I do or do not carry. Adding them up by eye would be a poor way to assign a color. [IRF4 experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3873608/) · [KITLG enhancer study](https://doi.org/10.1038/ng.2991) · [MC1R associations](https://doi.org/10.1093/hmg/ddz018)

**My hair has a slight genetic tilt toward curl at one site. I can’t call the direction of my scalp whorl from the other.** In a hair-texture survey, increasing copies of T at WNT10A `rs7349332 CT` tracked a small shift toward curlier hair. My one copy falls between the two homozygous genotypes in that statistical model. Whorl direction measures something else entirely. People can have hair of any texture growing outward in a spiral at the crown. A study of 2,149 Chinese participants and a replication cohort of 1,950 linked my `rs246829 CC` site to whorl direction. The authors describe C as associated with counterclockwise whorls in the text and Figure 1, while Table 1 labels T as the effect allele. With that discrepancy, a photo of my crown answers the personal question better than the paper. [Hair curl study, Table 7](https://doi.org/10.1371/journal.pgen.1000993) · [Scalp whorl study](https://pubmed.ncbi.nlm.nih.gov/37565938/)

**I have one C linked to a slightly less folded ridge inside the outer ear, a small average difference that leaves my own ear shape open. I also lack one allele linked to prominent ridges behind the upper front teeth.** The antihelix is the ridge just inside the outer rim of the ear. Researchers associated its degree of folding with `rs17023457 CT`. In a separate lab assay, a protein bound differently to the two DNA versions. I carry one of each. That is evidence the site can behave differently at the molecular level, but the shape of my ear involves many more steps. At `rs3827760 AA` in EDAR, the G allele associated with more pronounced ridges on the backs of upper incisors in Japanese participants is absent. Actual incisor shape varies within each genotype. [Ear morphology study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4491814/) · [Incisor study](https://pubmed.ncbi.nlm.nih.gov/19804850/)

**My two G copies are associated with permanent teeth coming in a little later during childhood.** Investigators counted permanent teeth that had erupted at different childhood ages. The G allele at ADK `rs7924176 GG` was associated with fewer erupted teeth at a given age. I carry two copies. Reports such as “3.5 fewer teeth” in this paper compare groups selected on *four* variants together. Assigning that difference to my one marker would considerably overstate the result. [Geller et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3169538/)

**My genotype points toward a slightly steeper cornea.** This transparent surface at the front of the eye bends incoming light. At RSPO1 `rs4074961 CC`, both copies carry the allele associated with a smaller radius, meaning a steeper curve. The average difference in a study of European and Asian cohorts was about 0.022 millimeters per allele. The paper also considered the length of the eye from front to back. Those two dimensions can partly compensate for each other, so an association with curvature alone cannot give a glasses prescription. [Corneal curvature meta-analysis](https://pmc.ncbi.nlm.nih.gov/articles/PMC7081241/)

**My GG genotype had slightly higher odds of left-handedness than genotypes carrying T, a difference too small to tell which hand I favor.** Researchers combined data from roughly 1.7 million people. At `rs3132584 GG`, I have the comparison genotype for a site near TUBB. Each T corresponded to an odds ratio of about 0.95 for left-handedness. That small shift was detectable because the study was so large. Seeing which hand I write with answers the personal question more reliably than reading this marker. [Cuellar-Partida et al., Table 1](https://pubmed.ncbi.nlm.nih.gov/32989287/)

## Muscle, sleep, and everyday experiences

**Yes, I have fast-twitch muscle fibers. My genotype predicts that those fibers lack one particular protein, alpha-actinin-3.** The `rs1815739 TT` call in ACTN3 translates to 577XX. Each T introduces a stop signal where the other version encodes the amino acid arginine. Alpha-actinin-3 helps organize the machinery that contracts fast-twitch fibers. People with two stop copies generally lack this particular protein and still have functioning fast-twitch fibers. The protein result leaves open my proportion of fast-twitch fibers, my sprint speed, and how I respond to training. [North et al., original protein study](https://pubmed.ncbi.nlm.nih.gov/10192379/)

**I might retain heat somewhat better during cold exposure. This is a much weaker prediction than the protein result.** A second team compared 42 men exposed to intermittent cold-water immersion under supervision. Among men with 577XX, 69% maintained core temperature above the prespecified threshold throughout the experiment, compared with 30% of those with 577RR. The authors also examined muscle recruitment during cooling. This describes how two selected groups responded in a lab. It gives no personal temperature or duration at which exposure becomes safe. [Wyckelsma et al., human experiment](https://pmc.ncbi.nlm.nih.gov/articles/PMC8008486/)

**I have a small genetic tilt toward an evening schedule.** The `rs35333999 CT` call contains one copy of the T allele in PER2, a gene in the molecular clock. Chang and colleagues report that T carriers tended to describe themselves as evening types. To investigate why, the team measured the rhythms of core temperature and melatonin under controlled conditions. The observed cycle was roughly 11–12 minutes longer in T carriers, averaged across each comparison. Only 63 people had a temperature-period measurement and 57 had a melatonin-period measurement. A longer internal cycle does not give someone's bedtime or imply they need extra sleep. [Chang et al., lab measurements and chronotype](https://pubmed.ncbi.nlm.nih.gov/30926824/)

**I carry one allele associated with slightly less car sickness. Another marker in my file points the other way.** A survey of 80,494 people asked how often they experienced car sickness. Near GPR26, `rs705145 AC` carries one copy of C. The study used the same forward-strand convention as the export and found a decrease of 0.051 points per C on its 0–3 scale. That is about one twentieth of the distance between two adjacent answer choices. It is a small average difference even though the statistical evidence was strong. [Hromatka et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC4383869/)

**My mosquito marker puts me among people somewhat more likely to say they get bitten more often than others.** A survey asked 16,576 people whether mosquitoes seemed more or less attracted to them than to other people. At `rs1858074 AA`, this file lacks the G allele linked to higher odds of saying mosquitoes were **less** attracted to the respondent (odds ratio 1.16 per G). What people notice can depend on their skin's reaction as well as on how many mosquitoes land. The researchers used a questionnaire rather than counting landings or bites. [Jones et al., Results and Table 4](https://doi.org/10.1093/hmg/ddx036)

**I can’t reliably predict whether bright sunlight makes me sneeze.** Two studies found opposite directions for the T allele at my `rs10427255 TT` marker. In the original U.S. survey, 446 of 1,614 TT respondents reported the reflex (27.6%), compared with 453 of 1,130 CC respondents (40.1%). A later study of 3,417 people in China found T associated with *higher* odds. My own experience on stepping into sunlight answers the question more directly. [Eriksson et al., Table 10](https://doi.org/10.1371/journal.pgen.1000993), [Chinese cohort](https://pmc.ncbi.nlm.nih.gov/articles/PMC6428856/)

## Growth and proportions

**My index finger may be a little longer relative to my ring finger than this marker would suggest for someone with CC.** The `rs314277 AC` call in LIN28B has one A. Medland and colleagues measured the length of the index finger divided by the length of the ring finger in British and Australian children and adolescents. The relatively uncommon A allele tracked with a modest increase in that ratio, including in a separate British replication sample. A higher ratio can still be below 1.0, so the result does not tell which of someone's fingers is longer. [Medland et al.](https://pubmed.ncbi.nlm.nih.gov/20303062/)

**I carry two copies of an allele linked to slightly taller adult stature.** The `rs1042725 CC` call near the end of HMGA2 has two copies of C. In an early study of common variants related to height, each C corresponded to about 0.4 cm greater adult height, and the marker accounted for about 0.3% of variation. That small share leaves people of very different heights with the same genotype. [Weedon et al.](https://pubmed.ncbi.nlm.nih.gov/17767157/)

**For birth weight, I carry one allele associated with weighing slightly less at birth.** My `rs900400 CT` call is between LEKR1 and CCNL1. In six European birth cohorts with 13 follow-up studies, the child's own C allele was associated with lower average birth weight. The estimated effect was on the order of tens of grams. The study could not determine which nearby gene was responsible. It is a clue about differences across many pregnancies and cannot reconstruct an individual birth weight. [Freathy et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC2862164/)

## Blood group chemistry

**My most likely ABO group is O. The marker leaves my Rh positive/negative status open.** `rs8176719 DD` denotes a deletion on each copy of this autosomal marker. In the common O allele, losing one coding base shifts how the ABO enzyme is translated. The inactive enzyme leaves a precursor sugar, H, on the red cell surface. The active A and B enzymes add different sugars to that precursor. UK Biobank used this deletion in a multi-marker algorithm for inferring ABO groups. Blood transfusion decisions require laboratory typing. [UK Biobank method](https://biobank.ndph.ox.ac.uk/ukb/field.cgi?id=23165), [NCBI blood group reference](https://www.ncbi.nlm.nih.gov/books/NBK2267/)

**I am likely a secretor, meaning I probably have H blood group antigen in my saliva.** A different enzyme, FUT2, helps produce H antigen in secretions such as saliva. `rs601338 GG` retains the coding G on both copies. The A at this site creates a stop signal and is a common cause of nonsecretor status when present twice. Other FUT2 variants can reduce or abolish function too. This result fits the usual secretor pattern and illustrates how different genes help put related sugars on red cells and in saliva. [Soejima and Koda](https://pubmed.ncbi.nlm.nih.gov/33667483/)

**My likely Duffy type is Fy(a−b+), meaning my red cells probably display Fyᵇ.** The ACKR1 gene encodes a receptor that binds chemokines, small proteins that cells use as signals. The Duffy blood group reflects differences in this receptor. `rs12075 AA` encodes the usual Fyᵇ form on both copies, and `rs2814778 TT` retains the usual red-cell promoter sequence. Two additional variants listed in the reference's genotype table, `rs34599082 CC` and `rs13962 GG`, also match its usual Fy(a−b+) pattern. This is a DNA-based comparison with known allele combinations. Clinical antibody and antigen typing provides separate information. [Duffy molecular genetics, Table II](https://pmc.ncbi.nlm.nih.gov/articles/PMC5770319/)

**My red cells likely display both Kidd antigens and the common Coᵃ form of the Colton antigen.** Red cells have many surface features besides ABO sugars. At `rs1058396 AG`, I have the two common letters that distinguish Jkᵃ and Jkᵇ on the Kidd urea transporter. At `rs28362692 CC`, both calls correspond to alanine at position 45 of aquaporin-1, associated with Coᵃ in the Colton system. Two ordinary transport proteins, one moving urea and one moving water, provide sites where antibodies can distinguish people’s red cells. These calls identify common molecular forms. Actual compatibility requires blood-bank testing. [Kidd and Colton allele table](https://pmc.ncbi.nlm.nih.gov/articles/PMC7590766/) · [Kidd transporter](https://www.ncbi.nlm.nih.gov/books/NBK2272/) · [Colton variant](https://www.ncbi.nlm.nih.gov/clinvar/RCV000019424.2/)

## Proteins, minerals, and chromosome ends

**I carry two copies of a marker associated with longer chromosome ends in white blood cells. My own telomere lengths remain unknown.** At TERT `rs2736100 CC`, both copies carry the allele associated with longer mean telomeres in white blood cells. Telomeres are the repeat sequences at the ends of chromosomes. TERT encodes the enzyme component of telomerase that can extend them. Study estimates for this marker were around 94 DNA base pairs per C, averaged across people. A marker in TERT cannot count the repeats actually present in a person's cells or give someone's biological age. [Codd et al.](https://pubmed.ncbi.nlm.nih.gov/23535734/), [effect allele and estimate, Table 1](https://academic.oup.com/hmg/article/24/18/5356/688710)

**I carry one allele associated with slightly higher circulating calcium.** The `rs1801725 GT` call carries one T in CASR, a receptor that senses calcium outside cells. A study covering 12,865 people of European and Indian Asian descent reported a mean increase of about 0.019 mmol/L in serum calcium per T. The example value the authors used for a typical concentration was 2.25 mmol/L. The size of that comparison helps put a statistically strong association into perspective. An actual calcium result requires a blood sample. [Kapur et al.](https://doi.org/10.1371/journal.pgen.1001035)

**I carry one allele associated with more transferrin, the protein that transports iron in my blood.** At `rs3811647 AG`, I have one A and one G. In 1,316 people studied in rural Gambia, AA participants averaged 21% more transferrin than GG participants. The authors estimated roughly 9.5% higher transferrin per A and found lower transferrin saturation in the AA group. They found no significant difference in serum iron across genotypes. The amount of carrier protein and the amount of iron it holds can vary separately. Blood tests would be needed to know either value for me. [Gambian cohort, Figure 4 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC8044158/)

**I have the higher-activity form of COMT at this site.** At `rs4680 GG`, both copies encode valine at residue 158 of the membrane-bound COMT enzyme. COMT helps chemically modify catechols, including neurotransmitters such as dopamine. A study of 108 postmortem prefrontal cortex specimens found that Val158Met tracked with the amount of COMT protein and its activity. Val was the higher-activity form. A tissue assay supports an interpretation about enzyme function. It does not provide a personal dopamine measurement or support a personality label. [Chen et al.](https://pubmed.ncbi.nlm.nih.gov/15457404/), [ClinPGx allele mapping](https://www.clinpgx.org/rsid/rs4680)

## More observations from the catalog

A single marker can appear under several traits. The examples below use called markers that match both the rsID and the primary genomic position. They illustrate how to follow a result past the first 50. Each research paper describes its own scale and participants.

| My call | What the researchers measured | How I read it |
|---|---|---|
| `rs2472297 CT` | Tea consumption in 336,898 participants of European ancestry. | **I carry one T linked to drinking a little more tea on average.** The same allele tracked coffee intake in a separate study. The tea result is on its own questionnaire scale. It gives no conversion between cups of tea and cups of coffee. [Tea study](https://pubmed.ncbi.nlm.nih.gov/31046077/) |
| `rs1195218 AG` | A second car-sickness signal, near AUTS2, in the same survey as the GPR26 finding above. | **My two car-sickness markers point in opposite directions. I can’t use them to tell whether I get carsick.** Here my G tracked about 0.095 points higher on the 0–3 scale. That direction differs from the C at my GPR26 marker. The same person can carry alleles pointing in both directions. The two selected rows are an incomplete account of the genetics of motion sickness. [Study and score definitions](https://pmc.ncbi.nlm.nih.gov/articles/PMC4383869/) |
| `rs2073643 TT` | Self-reported mosquito bite size in 84,724 participants of European ancestry. | **I have two copies of the allele linked to reporting larger mosquito-bite bumps.** This study asked about the skin reaction to a bite. Two people bitten equally often could still report different bump sizes. [Mosquito bite study](https://pubmed.ncbi.nlm.nih.gov/28199695/) |
| `rs882367 CC` | Sitting height divided by standing height. | **My two Cs lean toward a slightly smaller share of my height in my upper body.** The study divided seated height by standing height in its European-ancestry analysis. Someone can have exactly the same standing height as someone else yet have a different proportion of that height in their legs. The published effect is on the study's analysis scale. [Sitting height study](https://pubmed.ncbi.nlm.nih.gov/25865494/) |
| `rs13107325 CC` | Self-reported walking pace in 450,967 participants of European ancestry. | **I carry two Cs linked to describing my usual walking pace as faster.** Participants rated their own pace. Converting the reported effect to a personal walking speed in miles per hour would require measurements the survey did not take. [Walking pace study](https://pubmed.ncbi.nlm.nih.gov/33128006/) |
| `rs143384 AA` | Grip strength at baseline in 404,112 participants of European ancestry. | **My two As are linked to a small decrease in average grip strength.** The researchers measured grip at the start of the study. A dynamometer measures my grip directly, while this result concerns the distribution across participants. [Grip strength study](https://pubmed.ncbi.nlm.nih.gov/40374629/) |
| `rs4864809 GG` | Beard thickness in 2,922 Latin American participants. | **My GG call leaves my beard thickness unresolved.** My marker appears at the study position, but the catalog gives the effect allele as `?` and leaves the effect size blank. From this record alone I can say the site was studied, with no basis to label GG as a thicker or thinner beard. [Hair morphology study](https://pubmed.ncbi.nlm.nih.gov/26926045/) |
| `rs12651896 TT` | Eyebrow thickness in samples of Han Chinese, Uyghur and Latin American ancestry. | **My TT call leaves my eyebrow thickness unresolved.** The catalog names C as the effect allele, shows a significant association, and leaves the effect estimate blank. TT contains zero Cs. A p-value by itself cannot tell me the direction or the visible size of the difference. [Eyebrow study](https://pubmed.ncbi.nlm.nih.gov/30248107/) |

## Searching the full maps

### One entry for every marker

[markers.tsv.gz](data/markers.tsv.gz) preserves all 963,049 rows in export order, including private probe IDs and no-calls. For each marker it adds call status, transcript and exon overlaps, and counts of GWAS Catalog rows. For example, at `rs4988235` the physical position falls in MCM6 while the lactase-persistence association concerns regulation of LCT. The gene a marker sits in and the gene whose activity it influences can differ. [GENCODE release 19](https://www.gencodegenes.org/human/release_19) · [Lactase regulation](https://mgc.ucsc.edu/training/education/lactase.html)

| GENCODE v19 position category | Markers | What the label means |
|---|---:|---|
| Exonic | 83,945 | At least one transcript has an exon covering this base. Exons can include untranslated regions and noncoding RNA. |
| Within a transcript span only | 468,221 | The base lies within a transcript's start and end, outside every exon in this annotation. |
| Outside annotated transcripts | 406,953 | No transcript in this reference spans the point. Regulatory sites can fall here. |
| Mitochondrial reference handled separately | 3,930 | The hg19 track and the export use different mitochondrial reference conventions. See the mitochondrial map below. |

The first two groups account for 552,166 marker records. The mapper converts one-based positions from the export to UCSC’s zero-based, half-open interval convention. Multiple gene names at a position can all be correct when transcripts overlap. For an insertion or deletion call the annotated position is the probe’s anchor. Assigning effects to its entire sequence would need the actual alleles and breakpoints. [UCSC GENCODE track](https://genome.ucsc.edu/cgi-bin/hgTrackUi?db=hg19&g=wgEncodeGencodeV19)

### Published trait associations

[gwas.tsv.gz](data/gwas.tsv.gz) retains all 267,346 source rows whose exact rsID appears in the export. The December 2026 UCSC hg19 snapshot contained 1,115,203 genomic placements. Among matches, 236,422 have the same primary chromosome and base as my probe, 30,858 map elsewhere or to an alternate sequence, and 66 differ in position on the same chromosome. A repeated publication on an alternate assembly segment adds a row without providing an independent observation. [UCSC GWAS track](https://genome.ucsc.edu/cgi-bin/hgTrackUi?db=hg19&g=gwasCatalog)

**75,063** markers have both a personal call and a published row at the same rsID and base. That subset links to **5,838** distinct publications and **27,246** distinct trait descriptions. Trait descriptions can be overlapping outcomes, questionnaire fields, measurements in different tissues, or different names for much the same thing. For the other called markers, a missing record can mean a site was never a reported lead variant, appears under a different identifier, or was studied in a resource outside this snapshot. Many functional variants are documented in experiments a GWAS catalog was never designed to collect.

The columns `initSample` and `replSample` give the sample descriptions supplied by the catalog. `riskAllele` is the historical name of the field containing the reported effect allele. For coffee consumption, an allele can just mean a tendency toward slightly more cups. `orOrBeta` can hold an odds ratio or a regression coefficient. Read it together with `ci95`, which can contain the units and direction, and the original paper via `pubMedID`. A match by rsID and base still requires checking which strand and phenotype coding the paper used before counting copies. [Catalog field definitions](https://www.ebi.ac.uk/gwas/docs/fileheaders/)

### Searching from a local checkout

Find my coffee call in the raw export, then see which gene intervals overlap it. The first command prints the four original fields. The second prints the marker table's header and matching row.

```sh
grep -w '^rs762551' deanome.txt
gzip -dc data/markers.tsv.gz | awk -F '\t' 'NR == 1 || $1 == "rs762551"'
```

Find coffee-consumption studies at a specific rsID. This checks both call and position, then prints the raw call, reported trait, effect allele, estimate, and paper ID. Remove the coffee filter to see what else researchers studied at that position.

```python
import csv
import gzip

with gzip.open("data/gwas.tsv.gz", "rt", encoding="utf-8") as table:
    for row in csv.DictReader(table, delimiter="\t", quoting=csv.QUOTE_NONE):
        if (row["name"] == "rs2472297" and row["coordinate_status"] == "same_base"
                and row["local_call"] != "--" and "coffee" in row["trait"].lower()):
            print(row["local_call"], row["trait"], row["riskAllele"],
                  row["orOrBeta"], row["ci95"], row["pubMedID"], sep=" | ")
```

### ClinVar allele index

The [ClinVar table](data/clinvar.tsv.gz) matches 44,360 export markers to 51,353 distinct ClinVar variation records. Its 53,232 rows each compare one probe call with one specific single-base alternate allele. A site can have several ClinVar records for different alternate letters, and different probes can share a coordinate. The source snapshot contains 4,621,954 records, including 4,290,351 records with one A/C/G/T reference base and one different A/C/G/T alternate base. [NCBI release](https://ftp.ncbi.nlm.nih.gov/pub/clinvar/vcf_GRCh37/clinvar_20261208.vcf.gz) · [ClinVar file coverage](https://www.ncbi.nlm.nih.gov/clinvar/docs/downloads/)

| Contents of the exported call relative to this row | Rows |
| --- | ---: |
| Reference letter only | 37,388 |
| Reference and alternate letters | 6,904 |
| Alternate letter only | 4,709 |
| Reference plus a different letter | 1,343 |
| Different letter(s) only | 964 |
| Missing call (`--`) | 1,556 |
| Unsupported probe notation (insertion/deletion codes) | 368 |

The join uses the same GRCh37 chromosome and 1-based coordinate. For 33,808 rows, both sources also provide the same rsID. For the other 19,424 rows at least one source lacks a comparable rsID, and the table labels those matches `coordinate_only`. It excludes 803 candidate probe–record pairs with conflicting rsIDs. Chromosome MT requires a ClinVar HGVS expression on NC_012920.1, the revised Cambridge reference used by 23andMe. [23andMe reference documentation](https://github.com/23andMe/seqseek)

The count columns give the number of occurrences of each letter in the exported call. A one-letter call contributes one observed letter. `other_count` counts letters outside a row’s reference/alternate pair. The `germline_classification` and `germline_review` columns copy ClinVar’s aggregate CLNSIG and CLNREVSTAT for the **specified alternate allele**, even when that letter is absent in the export. In 5,502 rows the source has no standalone germline classification. A period denotes missing data. The variation link opens the submission evidence, conditions, dates, and disagreements. Interpreting any finding in an individual requires evidence beyond a consumer probe, including confirmation of the allele, condition, and inheritance. [ClinVar review status](https://www.ncbi.nlm.nih.gov/clinvar/docs/review_status/)

To rebuild with the exact 2026-12-08 reference, run from the repository root:

```sh
curl -fL https://ftp.ncbi.nlm.nih.gov/pub/clinvar/vcf_GRCh37/clinvar_20261208.vcf.gz -o /tmp/clinvar_20261208.vcf.gz
python3 scripts/map_clinvar.py /tmp/clinvar_20261208.vcf.gz
```

The mapper checks the pinned compressed VCF SHA-256, writes the output atomically, and prints source metadata, input and output checksums, and match totals as JSON. The compressed VCF SHA-256 is `736f9ad658eb013b8798387fe9206a312667e09bc4c6e43096a4a80f5a104cba`. Its MD5 matches NCBI’s published `5086a44b061d80336bc151936e773905`. The generated index SHA-256 is `5351248f88b8f5585b6b3a924ca96696cbbe7e6ff19e212fdb2b358b90ce92fb`.

### Coverage by chromosome

The final column counts marker IDs with at least one GWAS Catalog row at the same rsID and primary base. It includes markers with missing calls because it describes the panel's coverage. Exon counts in this table come from the nuclear GENCODE mapping.

| Chromosome | Markers | Called | In a GENCODE exon | Same-site GWAS match |
|---|---:|---:|---:|---:|
| 1 | 77,016 | 75,147 | 8,224 | 6,618 |
| 2 | 77,427 | 75,604 | 5,932 | 6,499 |
| 3 | 63,330 | 61,820 | 4,782 | 4,931 |
| 4 | 55,049 | 53,679 | 3,078 | 3,673 |
| 5 | 56,048 | 54,727 | 3,831 | 4,262 |
| 6 | 63,269 | 61,574 | 5,159 | 6,927 |
| 7 | 51,032 | 49,676 | 4,069 | 3,855 |
| 8 | 49,234 | 47,989 | 2,934 | 3,856 |
| 9 | 42,982 | 41,913 | 2,941 | 3,351 |
| 10 | 50,350 | 49,133 | 3,316 | 3,817 |
| 11 | 47,988 | 46,770 | 5,285 | 4,217 |
| 12 | 47,178 | 45,981 | 4,752 | 3,837 |
| 13 | 36,111 | 35,188 | 1,607 | 2,043 |
| 14 | 30,860 | 30,052 | 2,702 | 2,259 |
| 15 | 28,419 | 27,746 | 2,626 | 2,664 |
| 16 | 30,188 | 29,392 | 3,864 | 2,730 |
| 17 | 26,771 | 26,057 | 4,749 | 2,835 |
| 18 | 27,979 | 27,339 | 1,554 | 1,752 |
| 19 | 18,591 | 17,962 | 4,466 | 2,116 |
| 20 | 23,849 | 23,313 | 1,992 | 2,169 |
| 21 | 13,413 | 13,059 | 1,121 | 849 |
| 22 | 14,121 | 13,635 | 1,988 | 1,247 |
| X | 26,008 | 24,769 | 2,844 | 457 |
| Y | 1,906 | 885 | 129 | 5 |
| MT | 3,930 | 3,806 | 0 | 0 |

### Mitochondrial DNA

The [mitochondrial map](data/mitochondrial.tsv) places each of the 3,930 MT markers on the revised Cambridge Reference Sequence, NC_012920.1. At least one marker falls in each of the 37 mitochondrial genes. In this export, 3,240 MT markers overlap one gene, 16 overlap two, and 674 fall outside gene spans. A count of markers per gene expresses how a chip was designed. It gives neither the proportion of mitochondrial molecules carrying a change nor a complete mitochondrial sequence. [NCBI reference sequence](https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1/) · [23andMe mitochondrial reference](https://github.com/23andMe/seqseek#the-mitochondria)

I also checked the coordinates of the 483 mitochondrial rsIDs against an Ensembl mitochondrial snapshot on the same reference sequence. Of these, 395 agreed exactly, 81 had no matching ID, and seven differed by one or two bases. For those seven, the two positions still overlap the same set of genes, but the discrepancy matters for any base-level interpretation. The table preserves both positions and labels the comparison. The other 3,447 probes have internal IDs. [Ensembl overlap endpoint](https://rest.ensembl.org/documentation/info/overlap_region)

### Reproducing the maps

The three scripts use the Python standard library. They read the export locally. The reference downloads contain gene coordinates, study results, and allele classifications. The UCSC and Ensembl download URLs change over time. Compare the input checksums before expecting identical results. [Input and output SHA-256 values for the nuclear and GWAS maps](data/summary.json)

```sh
curl -fL https://hgdownload.soe.ucsc.edu/goldenPath/hg19/database/gwasCatalog.txt.gz -o /tmp/deanome-gwas.txt.gz
curl -fL https://hgdownload.soe.ucsc.edu/goldenPath/hg19/database/wgEncodeGencodeCompV19.txt.gz -o /tmp/deanome-gencode.txt.gz
python3 -B scripts/map_export.py --gwas /tmp/deanome-gwas.txt.gz --gencode /tmp/deanome-gencode.txt.gz

curl -fL 'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=NC_012920.1&rettype=gbwithparts&retmode=text' -o /tmp/deanome-mt.gb
curl -fL 'https://rest.ensembl.org/overlap/region/human/MT:1-16569?feature=variation;content-type=application/json' -o /tmp/deanome-mt-check.json
python3 -B scripts/map_mitochondrial.py --refseq /tmp/deanome-mt.gb --ensembl /tmp/deanome-mt-check.json
```

The mitochondrial reference snapshot had SHA-256 `7530d659e7174272372814edfecb2ece1f87a444395a861fcdf1b977c4aa5c1f`, the Ensembl response had `6a27ece0082e1fa86e2380ae4fe77cb6c5418c3495d2d00c38e3989c1e3f821d`, and the resulting mitochondrial table had `61be7e0999a3e008b227acf1ae4cac30cea38e0c8f1d11ee57608772f93c2a6f`. The ClinVar section above gives its separate release, checksum, and rebuild command. The underlying export has SHA-256 `5205a70f6769340982b5943c2e84da1b73d937d9a9b01d2b506952f908343380`.

### Scope and sources

The reference tables cover published GWAS Catalog entries in the UCSC hg19 track, GENCODE v19 transcript and exon positions, RefSeq mitochondrial gene positions, and the specified ClinVar SNVs. Other sources, later studies, merged rsIDs, untyped variants, repeat lengths, structural variants, and unmeasured traits can add information. A well-mapped position often still has no defensible personal interpretation. The human-readable entries are the places where the phenotype, allele, and experiment could be explained together.

My contribution is available under the repository's [CC0 dedication](LICENSE). Reference records retain their source attribution and applicable terms. The `pubMedID` and ClinVar variation links are included so anyone can check what the original researchers or submitters actually reported. [GWAS Catalog and terms](https://www.ebi.ac.uk/gwas/docs/about/) · [GENCODE](https://www.gencodegenes.org/human/release_19) · [NCBI ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/)
