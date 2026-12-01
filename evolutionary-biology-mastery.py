#!/usr/bin/env python3
"""Evolutionary biology mastery trainer: study notes, mastery quiz, exam plan."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import mc, typed, run_app  # noqa: E402

EVO = "Evolution Basics"
EVID = "Evidence for Evolution"
GEN = "Variation, Genes & Heredity"
SEL = "Natural Selection & Adaptation"
POP = "Population Genetics"
SPEC = "Speciation & Macroevolution"
PHYLO = "Phylogenetics & Tree of Life"
HUM = "Human & Applied Evolution"

CATEGORIES = [EVO, EVID, GEN, SEL, POP, SPEC, PHYLO, HUM]

QUESTIONS = []

# Evolution Basics
QUESTIONS += [
    mc("evo-def", EVO, "In biology, evolution is best defined as:",
       ["Change in inherited traits of populations across generations", "An individual adapting during its lifetime",
        "Progress toward greater complexity", "Any change in behavior"], 0,
       "Evolution is descent with modification: inherited change in populations over generations."),
    mc("evo-pop", EVO, "Which level of biological organization evolves?",
       ["Individual organisms", "Populations", "Single organs", "Ecosystems only"], 1,
       "Populations evolve as allele frequencies change across generations; individuals develop or acclimate."),
    typed("evo-earth-age", EVO, "About how old is Earth, in billions of years? (Enter a number.)", "4.54",
          "Earth formed about 4.54 billion years ago; life appeared roughly 3.7-4.0 billion years ago.",
          accept=["4.5", "4.6", "4.54 billion"]),
    mc("evo-common-ancestor", EVO, "Humans and chimpanzees share a common ancestor means:",
       ["Humans evolved from modern chimpanzees", "Both descended from an older shared population",
        "Chimpanzees are primitive humans", "They are unrelated"], 1,
       "Modern humans and chimpanzees are sister lineages; neither is ancestral to the other."),
    mc("evo-mechanism-not", EVO, "Which is NOT an evolutionary mechanism?",
       ["Mutation", "Natural selection", "Gene flow", "A goal-directed need to adapt"], 3,
       "Mutations do not arise because needed. Evolution has no foresight; selection, drift, gene flow, and mutation act."),
    mc("evo-acclimation", EVO, "A person tans after sun exposure. Why is this not evolution?",
       ["It is inherited by offspring", "It does not change inherited alleles or population gene pool",
        "Skin color is not genetic", "Evolution only happens in animals"], 1,
       "Tanning is acclimation, a within-lifetime response, not inherited population change."),
    mc("evo-fitness", EVO, "In evolutionary terms, fitness is best measured by:",
       ["Physical strength", "Lifespan alone", "Relative reproductive success in a given environment", "Body size"], 2,
       "Fitness is relative reproductive success compared with others in the same environment."),
    mc("evo-theory", EVO, "In science, calling evolution a 'theory' means:",
       ["It is an unproven guess", "A well-supported explanatory framework backed by evidence",
        "It is proven beyond revision", "It is only a hypothesis"], 1,
       "Scientific theories integrate evidence and make testable predictions; they are not casual guesses."),
    mc("evo-scales", EVO, "Microevolution refers to:",
       ["Evolution within populations/species over shorter timescales", "Evolution only of microbes",
        "The origin of life", "Changes that cannot be observed"], 0,
       "Microevolution is allele-frequency change within populations; macroevolution describes larger patterns above species level."),
    mc("evo-not-ladder", EVO, "Why is evolution not a ladder of progress?",
       ["All species stopped evolving", "Lineages branch and adapt to local environments; no universal endpoint",
        "Only humans evolve", "Complexity always decreases"], 1,
       "Evolution produces branching trees. Traits are favored or not depending on environment and history."),
]

# Evidence for Evolution
QUESTIONS += [
    mc("evid-fossil", EVID, "Transitional fossils are valuable because they:",
       ["Prove evolution has no gaps", "Show intermediate traits consistent with descent with modification",
        "Are always direct ancestors of living species", "Only occur in dinosaurs"], 1,
       "Transitional fossils show combinations of traits predicted by common ancestry; they may be relatives, not direct ancestors."),
    mc("evid-homology", EVID, "Homologous structures are best explained by:",
       ["Similar function only", "Common ancestry", "Random chance", "Independent creation of identical genes"], 1,
       "Homologies share underlying structure due to inheritance from a common ancestor, even if functions differ."),
    mc("evid-analogous", EVID, "Bird wings and insect wings are mainly:",
       ["Homologous as wings", "Analogous structures from convergent evolution",
        "Identical at the genetic level", "Evidence against evolution"], 1,
       "They serve similar functions but evolved independently; analogous traits reflect convergence, not recent common wing ancestry."),
    mc("evid-vestigial", EVID, "A vestigial structure is:",
       ["A useless structure that disproves evolution", "A reduced/remnant trait inherited from an ancestor where it had function",
        "A newly evolved adaptation", "Always harmful"], 1,
       "Vestigial traits persist as modified remnants; they can be reduced, repurposed, or neutral."),
    mc("evid-dna", EVID, "DNA sequence similarity among species provides evidence for evolution because:",
       ["All DNA is identical", "Closely related species share more inherited sequence similarity than distant ones",
        "DNA cannot mutate", "Only humans have DNA"], 1,
       "Molecular data show nested patterns of shared mutations consistent with common descent."),
    mc("evid-biogeography", EVID, "Island species often resemble nearby mainland species because:",
       ["They were created separately to match", "They descend from mainland colonizers that diversified",
        "Islands have no evolution", "Migration is impossible"], 1,
       "Biogeography matches descent with modification: colonists arrive, then diverge by drift, selection, and isolation."),
    mc("evid-embryology", EVID, "Similar embryonic stages across vertebrates suggest:",
       ["Embryos evolve independently", "Shared developmental pathways inherited from common ancestors",
        "Adult forms are identical", "Development is unaffected by genes"], 1,
       "Conserved developmental patterns reflect shared ancestry; later modifications produce adult diversity."),
    mc("evid-prediction", EVID, "A strong scientific theory should:",
       ["Avoid testable predictions", "Make testable predictions that can be supported or challenged by evidence",
        "Only explain past events", "Never change"], 1,
       "Evolutionary theory predicts patterns in fossils, genomes, biogeography, and observed adaptation."),
    typed("evid-tiktaalik", EVID, "Name the famous transitional fossil between fish and tetrapods found in Arctic Canada.", "Tiktaalik",
          "Tiktaalik had fish traits (scales, fins) and tetrapod-like traits (flat head, neck, robust fin bones).",
          accept=["tiktaalik roseae"]),
    mc("evid-convergence", EVID, "Convergent evolution produces:",
       ["Similar traits in unrelated lineages due to similar selective pressures",
        "Identical genomes", "Traits only by drift", "Loss of all adaptations"], 0,
       "Convergence explains analogous traits, like streamlined bodies in sharks and dolphins."),
]

# Variation, Genes & Heredity
QUESTIONS += [
    mc("gen-mutation", GEN, "The ultimate source of new genetic variation is:",
       ["Natural selection", "Mutation", "Genetic drift", "Nonrandom mating"], 1,
       "Mutation creates new alleles; selection and drift change their frequencies."),
    mc("gen-random-mutation", GEN, "Mutations are random with respect to:",
       ["Their chemical possibility", "Whether they are useful in the current environment",
        "Where DNA exists", "Whether they can occur at all"], 1,
       "Mutations occur without foresight; beneficial, neutral, or harmful depends on context."),
    mc("gen-allele", GEN, "An allele is:",
       ["A whole chromosome", "A variant form of a gene", "A protein only", "A population"], 1,
       "Alleles are alternative versions of a gene at the same locus."),
    mc("gen-genotype-phenotype", GEN, "Phenotype is:",
       ["Only DNA sequence", "Observable traits resulting from genotype and environment",
        "Always identical to genotype", "Only behavior"], 1,
       "Phenotype includes morphology, physiology, behavior; it is shaped by genes and environment."),
    mc("gen-recombination", GEN, "Sexual recombination affects evolution by:",
       ["Creating new alleles from nothing", "Shuffling existing alleles into new combinations",
        "Preventing variation", "Eliminating mutation"], 1,
       "Recombination and independent assortment generate new genotype combinations for selection to act on."),
    mc("gen-heritable", GEN, "For natural selection to cause evolution, a trait must be:",
       ["Visible to humans", "Heritable and associated with fitness differences",
        "Perfect", "Acquired during life only"], 1,
       "Selection requires heritable variation that affects reproductive success."),
    typed("gen-dna", GEN, "What molecule carries genetic information in most organisms?", "DNA",
          "DNA stores hereditary information; RNA can carry genetic information in some viruses.",
          accept=["deoxyribonucleic acid"]),
    mc("gen-germline", GEN, "Which mutations are most relevant to evolution in animals?",
       ["Somatic mutations in skin cells", "Germline mutations passed to gametes/offspring",
        "Mutations that disappear immediately", "Only silent mutations"], 1,
       "Only heritable mutations in germline cells can be transmitted to the next generation."),
    mc("gen-neutral", GEN, "A neutral mutation is one that:",
       ["Always benefits fitness", "Has little or no effect on fitness in a given context",
        "Is always lethal", "Cannot spread by drift"], 1,
       "Neutral mutations can change frequency by genetic drift and provide molecular variation."),
    mc("gen-variation", GEN, "Standing genetic variation is important because:",
       ["It prevents any evolution", "It gives populations raw material to respond to selection",
        "It means all individuals are identical", "It eliminates mutation"], 1,
       "Existing variation can allow rapid adaptation when environments change."),
]

# Natural Selection & Adaptation
QUESTIONS += [
    mc("sel-requirements", SEL, "Natural selection requires:",
       ["Variation, heritability, and differential reproductive success",
        "Only mutation", "A goal and planning", "Equal survival for all individuals"], 0,
       "If heritable traits affect reproductive success, advantageous variants tend to increase."),
    mc("sel-adaptation", SEL, "An adaptation is:",
       ["Any trait an organism wants", "A heritable trait that increased fitness in a particular environment",
        "Always perfect", "A trait that cannot change"], 1,
       "Adaptations are shaped by past selection; they are context-dependent and constrained."),
    mc("sel-directional", SEL, "Directional selection favors:",
       ["Intermediate phenotypes", "One extreme phenotype", "Both extremes over intermediates", "No phenotypes"], 1,
       "Directional selection shifts the population mean toward one extreme."),
    mc("sel-stabilizing", SEL, "Stabilizing selection typically:",
       ["Increases extremes", "Favors intermediate phenotypes and reduces variation",
        "Creates new species immediately", "Has no effect"], 1,
       "Stabilizing selection removes extremes, as in human birth weight selection."),
    mc("sel-disruptive", SEL, "Disruptive selection favors:",
       ["Only the mean", "Both extremes over intermediates", "Random individuals equally", "No heritable traits"], 1,
       "Disruptive selection can maintain variation and, with isolation, contribute to divergence."),
    mc("sel-sexual", SEL, "Sexual selection acts on traits that:",
       ["Improve digestion only", "Affect mating success", "Always increase survival", "Are never heritable"], 1,
       "Sexual selection can favor traits that improve mating success even if they carry survival costs."),
    mc("sel-tradeoff", SEL, "An evolutionary trade-off means:",
       ["A trait can have both benefits and costs", "Evolution always finds perfect solutions",
        "Traits have no genetic basis", "Selection stops"], 0,
       "Adaptations are compromises: e.g., bright mating displays may attract predators."),
    mc("sel-constraint", SEL, "Evolutionary constraints include:",
       ["Historical/developmental limits and trade-offs", "Unlimited possible designs",
        "No genetic influence", "Perfect foresight"], 0,
       "Evolution works with existing variation and history; it cannot engineer arbitrary optimal designs."),
    typed("sel-darwin", SEL, "Who co-published natural selection with Darwin in 1858?", "Alfred Russel Wallace",
          "Darwin and Wallace independently conceived natural selection; their papers were presented jointly in 1858.",
          accept=["wallace", "alfred wallace", "a. r. wallace"]),
    mc("sel-antibiotic", SEL, "Antibiotic resistance evolves quickly because:",
       ["Bacteria choose to mutate", "Large populations, fast generations, and strong selection act on existing variation",
        "Antibiotics create resistance genes from nothing", "Resistance is never heritable"], 1,
       "Selection increases pre-existing or newly arisen resistant variants; rapid reproduction accelerates change."),
]

# Population Genetics
QUESTIONS += [
    mc("pop-gene-pool", POP, "A gene pool is:",
       ["All genes in one individual", "All alleles in a population",
        "Only dominant alleles", "A physical water body"], 1,
       "The gene pool is the population's total set of alleles at loci of interest."),
    mc("pop-drift", POP, "Genetic drift is:",
       ["Directed adaptation", "Random change in allele frequencies",
        "Movement of individuals between populations", "Mutation caused by need"], 1,
       "Drift is sampling error in reproduction; it is strongest in small populations."),
    mc("pop-bottleneck", POP, "A population bottleneck occurs when:",
       ["Population grows rapidly", "Population size drops sharply, reducing genetic variation",
        "Two species merge", "Mutation stops"], 1,
       "Bottlenecks can cause random loss of alleles and increase drift."),
    mc("pop-founder", POP, "The founder effect is:",
       ["Natural selection in large populations", "Drift when a small group establishes a new population",
        "Gene flow from many migrants", "A type of mutation"], 1,
       "Founders carry only a subset of source variation; allele frequencies may differ by chance."),
    mc("pop-gene-flow", POP, "Gene flow tends to:",
       ["Make populations more genetically similar", "Always create new species",
        "Prevent any allele movement", "Only occur in plants"], 0,
       "Migration and interbreeding move alleles between populations, reducing differentiation."),
    mc("pop-hwe", POP, "Hardy-Weinberg equilibrium assumes:",
       ["No mutation, migration, selection, drift, and random mating",
        "Strong selection and small population", "Nonrandom mating only", "Constant extinction"], 0,
       "HWE is a null model; deviations indicate evolutionary forces or nonrandom mating."),
    typed("pop-hwe-eq", POP, "In Hardy-Weinberg, p + q equals what?", "1",
          "For two alleles, allele frequencies p and q sum to 1; genotype frequencies are p^2 + 2pq + q^2.",
          accept=["1.0", "one"]),
    mc("pop-hwe-genotype", POP, "In Hardy-Weinberg, the heterozygote frequency is:",
       ["p^2", "2pq", "q^2", "p+q"], 1,
       "Under HWE: homozygous dominant p^2, heterozygous 2pq, homozygous recessive q^2."),
    mc("pop-small", POP, "Why is drift stronger in small populations?",
       ["Mutations are impossible", "Random sampling has larger proportional effects",
        "Selection cannot occur", "Gene flow is always higher"], 1,
       "In small populations, chance events can fix or lose alleles regardless of fitness."),
    mc("pop-fixation", POP, "Allele fixation means:",
       ["The allele is repaired", "The allele reaches frequency 1.0 in the population",
        "The allele is always beneficial", "The allele mutates back"], 1,
       "A fixed allele is the only allele at that locus in the population; others are lost."),
]

# Speciation & Macroevolution
QUESTIONS += [
    mc("spec-species-bsc", SPEC, "The biological species concept defines species by:",
       ["Physical appearance only", "Reproductive isolation among natural populations",
        "Habitat alone", "Genome size"], 1,
       "BSC emphasizes interbreeding and reproductive isolation; it has limits for asexual/fossil taxa."),
    mc("spec-allopatric", SPEC, "Allopatric speciation occurs when:",
       ["Populations diverge in the same place", "Geographic isolation separates populations",
        "Only polyploidy happens", "No barriers exist"], 1,
       "Geographic barriers reduce gene flow, allowing divergence by drift, mutation, and selection."),
    mc("spec-sympatric", SPEC, "Sympatric speciation occurs:",
       ["Only after geographic separation", "Within overlapping geographic ranges",
        "Never in nature", "Only in fossils"], 1,
       "Sympatric speciation can occur via polyploidy, host shifts, or strong assortative mating."),
    mc("spec-prezygotic", SPEC, "A prezygotic barrier:",
       ["Acts after fertilization", "Prevents mating or fertilization",
        "Only affects hybrids", "Is always geographic"], 1,
       "Prezygotic barriers include temporal, behavioral, mechanical, and gametic isolation."),
    mc("spec-postzygotic", SPEC, "Hybrid sterility is an example of:",
       ["Prezygotic isolation", "Postzygotic isolation", "Gene flow", "Homology"], 1,
       "Postzygotic barriers reduce hybrid viability or fertility after fertilization."),
    mc("spec-radiation", SPEC, "Adaptive radiation is:",
       ["Loss of all species", "Rapid diversification from a lineage into many ecological niches",
        "Only caused by drift", "The same as extinction"], 1,
       "Adaptive radiations often follow new opportunities like islands, mass extinctions, or key innovations."),
    typed("spec-polyploidy", SPEC, "What term describes having more than two complete chromosome sets, common in plant speciation?", "polyploidy",
          "Polyploidy can create instant reproductive isolation, especially in plants.",
          accept=["polyploid"]),
    mc("spec-macro", SPEC, "Macroevolution refers to:",
       ["Only allele changes within one generation", "Large-scale patterns above species level over long times",
        "Changes that cannot involve microevolution", "Individual development"], 1,
       "Macroevolution includes speciation, extinction, and major transitions; it builds on microevolutionary processes."),
    mc("spec-extinction", SPEC, "Mass extinctions can promote diversification because they:",
       ["Eliminate all life permanently", "Open ecological niches for surviving lineages",
        "Stop natural selection", "Prevent speciation"], 1,
       "After mass extinctions, surviving groups may radiate into vacated ecological roles."),
    mc("spec-gradual", SPEC, "Punctuated equilibrium proposes that:",
       ["Evolution never occurs", "Long stasis can be interrupted by relatively rapid change, often near speciation",
        "All change is slow and constant", "Fossils are irrelevant"], 1,
       "Both gradual change and punctuated patterns occur; the tempo of evolution can vary."),
]

# Phylogenetics & Tree of Life
QUESTIONS += [
    mc("phylo-tree", PHYLO, "A phylogenetic tree represents:",
       ["A ladder of superiority", "Hypotheses of evolutionary relationships/common ancestry",
        "Exact known ancestors for all nodes", "Only physical similarity"], 1,
       "Trees are hypotheses; branch patterns represent descent, not progress."),
    mc("phylo-node", PHYLO, "A node on a phylogenetic tree represents:",
       ["An extinction only", "A common ancestor/divergence point", "A living species always", "Random mutation"], 1,
       "Internal nodes represent inferred common ancestors where lineages split."),
    mc("phylo-clade", PHYLO, "A monophyletic clade includes:",
       ["An ancestor and all its descendants", "Species with similar looks only",
        "Only two species", "Ancestors but not descendants"], 0,
       "Monophyletic groups (clades) reflect true common ancestry; paraphyletic/polyphyletic groups do not."),
    mc("phylo-outgroup", PHYLO, "An outgroup is used to:",
       ["Make the tree prettier", "Root the tree and infer ancestral vs derived states",
        "Remove data", "Prove the tree is final"], 1,
       "Outgroups are related lineages outside the group of interest, helping polarize characters."),
    mc("phylo-parsimony", PHYLO, "Maximum parsimony prefers trees that:",
       ["Have the most changes", "Require the fewest evolutionary changes",
        "Ignore data", "Use only morphology"], 1,
       "Parsimony is a criterion; modern phylogenetics also uses likelihood and Bayesian methods."),
    mc("phylo-homoplasy", PHYLO, "Homoplasy is:",
       ["Shared ancestry", "Similarity not due to common ancestry, such as convergence or reversal",
        "A type of clade", "Always a mutation"], 1,
       "Homoplasy can mislead tree inference if not recognized; multiple characters help."),
    typed("phylo-luca", PHYLO, "What is the acronym for the last universal common ancestor?", "LUCA",
          "LUCA is the inferred most recent common ancestor of all current cellular life.",
          accept=["last universal common ancestor"]),
    mc("phylo-molecular", PHYLO, "Molecular clocks use:",
       ["Constant fossil sizes", "Mutation/sequence divergence rates to estimate divergence times",
        "Only behavior", "No calibration"], 1,
       "Molecular clocks are calibrated with fossils/geology and can vary across genes and lineages."),
    mc("phylo-rotate", PHYLO, "Rotating branches around a node:",
       ["Changes evolutionary relationships", "Does not change relationships",
        "Creates a new species", "Deletes data"], 1,
       "Tree topology is about branching order; node rotation is a visual change only."),
    mc("phylo-taxonomy", PHYLO, "Modern taxonomy aims to make named groups:",
       ["Polyphyletic", "Monophyletic", "Based only on color", "Independent of evolution"], 1,
       "Phylogenetic classification prefers groups that reflect common ancestry."),
]

# Human & Applied Evolution
QUESTIONS += [
    mc("hum-related", HUM, "Humans are most closely related to which living group?",
       ["Old World monkeys", "Chimpanzees and bonobos", "Gorillas only", "Orangutans only"], 1,
       "Humans share the most recent common ancestor with chimpanzees and bonobos."),
    typed("hum-bipedal", HUM, "What is the term for habitual walking on two legs?", "bipedalism",
          "Bipedalism is a key hominin adaptation that appeared early in human evolution.",
          accept=["bipedal"]),
    mc("hum-not-linear", HUM, "Human evolution is best described as:",
       ["A straight ladder to Homo sapiens", "A branching bush with multiple hominin lineages",
        "No change over time", "Independent from other primates"], 1,
       "Several hominin species coexisted at times; only Homo sapiens survives today."),
    mc("hum-lactase", HUM, "Lactase persistence in some adult humans is an example of:",
       ["Recent cultural change with no genetics", "Gene-culture coevolution/natural selection",
        "Genetic drift only", "A vestigial trait"], 1,
       "Dairy farming created selection favoring alleles that maintain lactase expression into adulthood."),
    mc("hum-sickle", HUM, "The sickle-cell allele persists in malaria regions because:",
       ["It is always harmful", "Heterozygotes can have a fitness advantage in malarial environments",
        "Malaria causes the mutation on demand", "It has no genetic basis"], 1,
       "Heterozygote advantage is a form of balancing selection."),
    mc("hum-antibiotic", HUM, "Antibiotic resistance is an applied example of:",
       ["Natural selection", "Lamarckian inheritance", "No evolution", "Only genetic drift"], 0,
       "Resistant microbes survive treatment and reproduce, increasing resistance allele frequency."),
    mc("hum-conservation", HUM, "Evolutionary principles help conservation by:",
       ["Ignoring genetic diversity", "Managing small populations, gene flow, and adaptive potential",
        "Preventing all change", "Eliminating mutation"], 1,
       "Conservation genetics uses drift, inbreeding, gene flow, and adaptation to guide management."),
    mc("hum-misuse", HUM, "Social Darwinism/eugenics were:",
       ["Valid scientific conclusions from evolution", "Misuses of evolutionary ideas to justify harmful policies",
        "The same as natural selection", "Required by genetics"], 1,
       "Evolution describes biological change; it does not justify social coercion or discrimination."),
    mc("hum-evo-medicine", HUM, "Evolutionary medicine studies:",
       ["Only fossils", "How evolutionary history shapes disease, immunity, and treatment",
        "How to stop evolution", "Only anatomy"], 1,
       "It explains pathogen evolution, antibiotic resistance, mismatch diseases, and trade-offs."),
    mc("hum-coexist", HUM, "Homo sapiens coexisted with other hominins such as Neanderthals. This supports:",
       ["Linear progression", "Branching human evolution", "No common ancestry", "Humans evolving from chimps"], 1,
       "Fossil and genetic evidence show overlapping hominin lineages and some interbreeding."),
]

STUDY = {
    EVO: """WHAT EVOLUTION IS
  Evolution: change in inherited traits/allele frequencies in a population across generations.
  Individuals do not evolve; populations do. Development/acclimation are within-lifetime changes.
  Fitness: relative reproductive success in a specific environment, not strength or size alone.

DEEP TIME
  Earth: ~4.54 billion years old. Life: ~3.7-4.0 billion years ago.
  Most of Earth's history was microbial. Animal diversification is relatively recent.

MECHANISMS
  Mutation: creates new alleles; random with respect to usefulness.
  Natural selection: nonrandom differential reproductive success.
  Genetic drift: random allele-frequency change; strongest in small populations.
  Gene flow: allele movement between populations via migration/mating.
  Nonrandom mating: changes genotype frequencies; can interact with selection.

COMMON MISCONCEPTIONS
  "More evolved" is wrong for living species; lineages have evolved since common ancestors.
  Humans did not evolve from modern chimpanzees; they share a common ancestor.
  Scientific theory = well-supported explanatory framework, not a guess.
  Evolution has no goal; adaptations are context-dependent and constrained.""",

    EVID: """LINES OF EVIDENCE
  Fossils: show change over time and transitional forms (e.g., Tiktaalik).
  Homology: shared structures/genes from common ancestry, even with different functions.
  Analogy/convergence: similar function from similar pressures, not recent common ancestry.
  Vestigial traits: reduced remnants of ancestral features.
  Embryology: conserved developmental pathways.
  Biogeography: distribution patterns match dispersal, isolation, and descent.
  Molecular biology: DNA/protein similarities form nested patterns.

USING EVIDENCE
  No single line is required alone; strength comes from convergence of independent evidence.
  Transitional fossils need not be direct ancestors; they can be close relatives on the tree.
  Predictions: if common descent is true, we expect nested hierarchies in genes and traits.""",

    GEN: """VARIATION AND HEREDITY
  Gene: DNA segment influencing a trait; allele: variant form of a gene.
  Genotype: genetic makeup; phenotype: observable traits from genotype + environment.
  Mutation: ultimate source of new alleles. Can be beneficial, neutral, or harmful by context.
  Germline mutations matter for inheritance in sexually reproducing animals.

RECOMBINATION
  Sexual reproduction shuffles alleles via independent assortment and crossing over.
  Recombination creates new genotype combinations; mutation creates new alleles.

HERITABILITY
  Natural selection requires heritable variation tied to fitness differences.
  Acquired traits are not inherited genetically unless they alter germline DNA (rare/usually not).""",

    SEL: """NATURAL SELECTION
  Requirements: variation, heritability, differential reproductive success.
  Selection acts on phenotypes; evolution is allele-frequency change in populations.

MODES OF SELECTION
  Directional: favors one extreme; mean shifts.
  Stabilizing: favors intermediates; reduces variation.
  Disruptive: favors both extremes; can increase variation.
  Balancing: maintains variation (e.g., heterozygote advantage).

ADAPTATION AND LIMITS
  Adaptation: heritable trait that increased fitness in a particular environment.
  Trade-offs: benefits come with costs (e.g., mating display vs predation).
  Constraints: history, development, genetics, physics; no perfect design.
  Sexual selection: traits affecting mating success can evolve even with survival costs.""",

    POP: """POPULATION GENETICS
  Gene pool: all alleles in a population. Allele frequency: proportion of an allele.

HARDY-WEINBERG (NULL MODEL)
  Assumptions: no mutation, no migration, no selection, very large population (no drift), random mating.
  Alleles: p + q = 1. Genotypes: p^2 + 2pq + q^2 = 1.
  Deviation suggests evolution or nonrandom mating.

DRIFT AND GENE FLOW
  Genetic drift: random sampling error; stronger in small populations; can fix or lose alleles.
  Bottleneck: sharp population reduction reduces variation.
  Founder effect: small colonizing group carries subset of variation.
  Gene flow: movement of alleles between populations; tends to homogenize populations.""",

    SPEC: """SPECIES AND SPECIATION
  Biological species concept: groups that interbreed naturally and are reproductively isolated.
  Limitations: asexual organisms, fossils, ring species, hybridization.

REPRODUCTIVE ISOLATION
  Prezygotic: habitat, temporal, behavioral, mechanical, gametic barriers.
  Postzygotic: reduced hybrid viability, reduced hybrid fertility, hybrid breakdown.

SPECIATION MODES
  Allopatric: geographic separation reduces gene flow.
  Sympatric: divergence in overlapping range (polyploidy, host shifts, assortative mating).
  Parapatric: adjacent populations with limited gene flow.

MACROEVOLUTION
  Includes speciation, extinction, adaptive radiation, and large-scale trends.
  Adaptive radiation: rapid diversification into niches after opportunity/key innovation.
  Mass extinctions reshape ecosystems and can enable later radiations.""",

    PHYLO: """PHYLOGENETICS
  Phylogenetic tree: hypothesis of evolutionary relationships.
  Node: common ancestor/divergence. Branch: lineage. Tip: taxon.
  Rooted tree shows direction of time; unrooted shows relationships without root.

READING TREES
  Relatedness is based on recency of common ancestry, not tip order.
  Rotating around a node does not change relationships.
  Clade/monophyletic group: ancestor + all descendants.
  Paraphyletic: ancestor + some descendants. Polyphyletic: excludes common ancestor.

METHODS AND DATA
  Homology supports trees; homoplasy (convergence/reversal) can mislead.
  Parsimony minimizes changes; likelihood/Bayesian methods model sequence evolution.
  Molecular clocks estimate divergence times but require calibration and caution.""",

    HUM: """HUMAN EVOLUTION
  Humans are primates; closest living relatives are chimpanzees and bonobos.
  Hominin evolution is branching, not linear. Multiple hominins coexisted.
  Key traits: bipedalism, tool use, brain expansion, culture, language.

APPLIED EVOLUTION
  Medicine: antibiotic resistance, pathogen evolution, cancer evolution, mismatch diseases.
  Agriculture: pest resistance, selective breeding, crop wild relatives.
  Conservation: genetic diversity, drift/inbreeding in small populations, gene flow management.

ETHICS AND MISUSE
  Evolutionary biology describes what happens, not what ought to be.
  Social Darwinism and eugenics misused evolutionary ideas to justify harm.
  Scientific claims require evidence; social policy requires ethical reasoning.""",
}

EXAM_OVERVIEW = """WHAT THIS COVERS
  Core concepts: mechanisms, evidence, genetics, selection, speciation, phylogeny, human evolution.
  Scenario judgment: identify mechanism, interpret trees, distinguish adaptation from acclimation.
  Common pitfalls: individuals evolve, goal-directed evolution, linear progress, "just a theory".

STUDY LOOP (4 WEEKS)
  Week 1: Evolution basics, evidence, variation/heredity.
  Week 2: Natural selection, adaptation, population genetics.
  Week 3: Speciation, macroevolution, phylogenetics.
  Week 4: Human/applied evolution, mixed review, missed-question repair.
  Daily: read one study guide, then run that category mastery test.
  Weekly: run all-topics mastery and rewrite missed explanations.

PRACTICE HABITS
  Draw phylogenetic trees and rotate nodes to test understanding.
  Calculate simple Hardy-Weinberg problems (p, q, p^2, 2pq, q^2).
  For each example, name mechanism: selection, drift, gene flow, or mutation.
  Distinguish homologous vs analogous traits.
  When reviewing mistakes, explain why the wrong answer is tempting.

EXAM TIPS
  Read carefully for "individual" vs "population" and "acclimation" vs "adaptation".
  In phylogeny questions, find the most recent common ancestor.
  If a trait is not heritable, selection cannot cause evolutionary change in it.
  "Best evidence" answers usually cite multiple independent lines or direct predictions.
  Verify claims against course materials and primary sources when needed."""

CONFIG = {
    "title": "Evolutionary Biology Mastery Trainer",
    "subtitle": "Core concepts, evidence, and scenarios until every question is correct.",
    "progress_file": os.path.expanduser("~/.evolutionary-biology-mastery-progress.json"),
    "categories": CATEGORIES,
    "questions": QUESTIONS,
    "study": STUDY,
    "exam_overview": EXAM_OVERVIEW,
    "disclaimer": (
        "Study aid only. Verify with course materials and primary sources "
        "(textbooks, peer-reviewed literature, reputable databases)."
    ),
}


if __name__ == "__main__":
    try:
        run_app(CONFIG)
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
