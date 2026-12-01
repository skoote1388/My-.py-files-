#!/usr/bin/env python3
"""Evolution interactive course: lessons, examples, checks, and mastery."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

from mastery_engine import mc, typed  # noqa: E402
from course_engine import run_course  # noqa: E402

EVO = "Evolution Basics"
EVID = "Evidence for Evolution"
VAR = "Variation & Heredity"
SEL = "Natural Selection"
POP = "Population Genetics"
SPEC = "Speciation & Macroevolution"
PHYLO = "Phylogenetics & Tree of Life"
HUM = "Human & Applied Evolution"

MODULES = []
QUESTIONS = []

MODULES += [
    {
        "id": "evolution-basics",
        "title": "What Evolution Is and Is Not",
        "category": EVO,
        "sections": [
            (
                "Defining evolution",
                """Evolution is descent with modification. In genetic terms, it is a change in the
inherited traits of a population across generations, usually measured as a change in
allele frequencies.

Key points:
  Individuals do not evolve. Populations evolve.
  Evolution is not a ladder toward a fixed goal.
  Living species are not "more evolved" than other living species; all have been
  evolving for the same amount of time since their shared ancestors.
  Evolution explains both the diversity of life and the nested similarities among
  living things.""",
            ),
            (
                "Deep time and the scale of life",
                """Earth formed about 4.54 billion years ago. Life was present by roughly 3.7 to
4.0 billion years ago. For most of that history, life was single-celled.

Geologic time is divided into eons, eras, periods, and epochs. The events most
people associate with evolution, such as the diversification of animals, occupy a
small fraction of Earth's history.

Evolution does not always require vast time. Bacteria, viruses, insects, and some
plants can show measurable evolutionary change in days, months, or years because
their generations are short.""",
            ),
            (
                "Mechanisms of change",
                """The main mechanisms that change allele frequencies are:

  Mutation: creates new alleles, but randomly with respect to what is useful.
  Natural selection: nonrandom differences in reproductive success.
  Genetic drift: random changes in allele frequencies, strongest in small populations.
  Gene flow: movement of alleles between populations through migration and mating.
  Nonrandom mating: changes genotype frequencies without necessarily changing allele
  frequencies.

Natural selection is not the only mechanism of evolution. Drift, gene flow, and
mutation can all cause evolution, and they often act together.""",
            ),
            (
                "Common misconceptions",
                """"Survival of the fittest" does not mean survival of the strongest. Fitness means
relative reproductive success in a particular environment.

Humans did not evolve from modern chimpanzees. Humans and chimpanzees share an
older common ancestor. Modern chimpanzees have also been evolving since that split.

Evolution is not "just a theory" in the everyday sense of a guess. In science, a
theory is a well-supported explanatory framework that organizes many observations
and makes testable predictions.

Evolution does not say that organisms can deliberately adapt because they need to.
Mutations arise without regard to need; selection and drift then change their
frequency.""",
            ),
        ],
        "examples": [
            {
                "problem": "A bacterial infection is treated with an antibiotic. A few bacteria already carry a mutation that reduces the drug's effect. Explain how the population can become resistant within days.",
                "steps": [
                    "The mutation was present before the antibiotic was applied. It did not arise because the bacteria needed it.",
                    "The antibiotic kills or inhibits susceptible bacteria, while resistant bacteria survive and reproduce.",
                    "The resistant bacteria pass the resistance allele to their descendants.",
                    "Because bacteria reproduce quickly, the frequency of resistance alleles rises rapidly. This is natural selection acting on existing variation.",
                ],
                "answer": "Selection favors pre-existing resistant variants, so the population becomes mostly resistant.",
            },
            {
                "problem": "A person spends time in the sun and their skin darkens. Is this evolution? Explain.",
                "steps": [
                    "The darkening is acclimation: a flexible response within one individual's lifetime.",
                    "It does not change the person's inherited alleles and is not passed to offspring.",
                    "Evolution requires inherited change in a population across generations.",
                ],
                "answer": "No. Tanning is acclimation, not evolution.",
            },
            {
                "problem": "What is wrong with the statement that humans evolved from monkeys?",
                "steps": [
                    "Humans and modern monkeys share a common ancestor, but neither modern group is the ancestor of the other.",
                    "The lineages leading to humans and to modern monkeys have both continued evolving for millions of years.",
                    "A more accurate statement is that humans and other apes share a common ancestor with Old World monkeys, and all primates share older common ancestors.",
                ],
                "answer": "Humans did not evolve from modern monkeys; they share common ancestors with them.",
            },
        ],
        "formulas": [
            "Evolution is change in inherited traits of a population across generations.",
            "Individuals do not evolve; populations do.",
            "Mechanisms: mutation, natural selection, genetic drift, gene flow, and nonrandom mating.",
            "Fitness is relative reproductive success in a given environment.",
            "Common ancestry explains nested similarities among species.",
            "Scientific theories are well-supported explanatory frameworks, not guesses.",
        ],
    },
]

QUESTIONS += [
    mc(
        "evo-definition",
        EVO,
        "In biology, evolution is best defined as:",
        [
            "Change in inherited traits of populations across generations",
            "An individual organism adapting during its lifetime",
            "A progression toward greater complexity",
            "Any change in an organism's behavior",
        ],
        0,
        "Evolution is descent with modification: inherited change in populations over generations, not change within a single individual.",
    ),
    mc(
        "evo-populations",
        EVO,
        "Which level of biological organization evolves?",
        ["Individual organisms", "Populations", "Single cells only", "Ecosystems only"],
        1,
        "Populations evolve because allele frequencies change across generations. Individuals may acclimate or develop, but they do not evolve.",
    ),
    typed(
        "evo-earth-age",
        EVO,
        "About how old is Earth, in billions of years? (Enter a number.)",
        "4.54",
        "Earth formed about 4.54 billion years ago. Life appeared by roughly 3.7 to 4.0 billion years ago.",
        accept=["4.5", "4.6", "4.54 billion"],
    ),
    mc(
        "evo-common-ancestor",
        EVO,
        "What does it mean that humans and chimpanzees share a common ancestor?",
        [
            "Humans evolved directly from modern chimpanzees",
            "Humans and chimpanzees are both descended from an older shared population",
            "Chimpanzees are older and more primitive than humans",
            "They are unrelated but happen to look similar",
        ],
        1,
        "Humans and chimpanzees are sister lineages descended from an older common ancestor. Neither modern species is ancestral to the other.",
    ),
    mc(
        "evo-mechanisms",
        EVO,
        "Which is NOT an evolutionary mechanism?",
        [
            "Mutation",
            "Natural selection",
            "Gene flow",
            "A goal-directed need to adapt",
        ],
        3,
        "Mutations do not arise because an organism needs them. Evolution has no conscious goal; mutation, selection, drift, and gene flow act without foresight.",
    ),
    mc(
        "evo-acclimation",
        EVO,
        "A person's skin darkens after sun exposure. Why is this not evolution?",
        [
            "The change is inherited by offspring",
            "The change is not inherited and does not alter the population's allele frequencies",
            "Skin color is not genetic",
            "Evolution only happens in animals",
        ],
        1,
        "Tanning is acclimation, a within-lifetime response. It does not change inherited alleles or the population's gene pool.",
    ),
    mc(
        "evo-fitness",
        EVO,
        "In evolutionary terms, fitness is best measured by:",
        [
            "Physical strength",
            "Lifespan alone",
            "Relative reproductive success in a given environment",
            "Body size",
        ],
        2,
        "Fitness is relative reproductive success: how many offspring an individual contributes to the next generation compared with others in the population.",
    ),
    mc(
        "evo-theory",
        EVO,
        "In science, calling evolution a 'theory' means:",
        [
            "It is an unproven guess",
            "It is a well-supported explanatory framework backed by many lines of evidence",
            "It has been proven beyond any possibility of revision",
            "It is the same as a hypothesis",
        ],
        1,
        "A scientific theory is a broad, well-tested explanation. It is supported by evidence and can be refined, but it is far stronger than a casual guess.",
    ),
]

MODULES += [
    {
        "id": "evidence",
        "title": "Evidence for Evolution",
        "category": EVID,
        "sections": [
            (
                "Fossils and transitional forms",
                """Fossils document organisms that lived in the past, including species that are now
extinct. Radiometric dating places them in time. The fossil record is incomplete
because most organisms never fossilize, but it still reveals major transitions.

Transitional forms have mosaic traits that combine features of older and younger
groups. Examples include Tiktaalik, which has fish and tetrapod features, and early
whale relatives that show a shift from land to water. "Transitional" does not mean
an organism was striving to become something else; it means a fossil falls near a
branch point in the tree of life.

The record also shows that extinction is common and that most species that ever
lived are extinct.""",
            ),
            (
                "Comparative anatomy and development",
                """Homologous structures share a common origin even when they have different functions.
The forelimbs of humans, bats, whales, and cats have the same underlying bone pattern,
modified for grasping, flight, swimming, or running.

Analogous structures have similar functions but different origins. Bird wings and
insect wings both support flight, but they evolved independently. Similarity from
independent evolution is called convergent evolution.

Vestigial structures are reduced remnants of structures that had a function in
ancestors. Examples include the human coccyx, whale pelvic bones, and reduced eyes
in some cave animals. Embryonic development can also reveal shared ancestry, though
development evolves and is not simply a replay of the past.""",
            ),
            (
                "Biogeography and molecular evidence",
                """Biogeography is the study of where species live. Isolated islands often contain
species that resemble nearby mainland species but are found nowhere else. Continental
drift helps explain why related fossils and living groups occur on continents that
were once connected.

Molecular biology provides another independent line of evidence. Closely related
species tend to have more similar DNA and protein sequences. Shared pseudogenes and
shared endogenous retrovirus insertions are especially strong evidence of common
ancestry because they are difficult to explain by convergence.

Molecular clocks use the accumulation of genetic differences to estimate divergence
times, but they must be calibrated with fossils or other known dates.""",
            ),
            (
                "Direct observation and consilience",
                """Evolution is not only inferred from the distant past. It is observed directly in
antibiotic-resistant bacteria, pesticide-resistant insects, changes in Darwin's
finches, stickleback fish, viruses, and long-term laboratory experiments.

Consilience means that independent lines of evidence converge on the same conclusion.
Fossils, anatomy, embryology, biogeography, and molecular data all support common
descent. No single piece of evidence stands alone; the strength comes from the
pattern across many fields.""",
            ),
        ],
        "examples": [
            {
                "problem": "The forelimbs of a human, a bat, and a whale have different functions but a similar bone arrangement. What kind of evidence is this, and what does it suggest?",
                "steps": [
                    "The similarity is structural and developmental, not merely functional.",
                    "The same bones are modified in different ways for grasping, flight, and swimming.",
                    "This pattern is homology: similarity due to inheritance from a common ancestor.",
                ],
                "answer": "Homologous structures suggest that these animals share a common ancestor.",
            },
            {
                "problem": "Bird wings and insect wings both allow flight. Does this mean birds and insects are closely related?",
                "steps": [
                    "The wings have different developmental origins and internal structures.",
                    "Flight evolved independently in each lineage.",
                    "This is analogy, produced by convergent evolution, not shared ancestry.",
                ],
                "answer": "No. The wings are analogous, not homologous.",
            },
            {
                "problem": "Human and chimpanzee genomes are about 98.8% identical in aligned sequence. Why is this evidence for common ancestry?",
                "steps": [
                    "Closely related species tend to accumulate fewer genetic differences since their split.",
                    "The molecular similarity agrees with anatomical, fossil, and biogeographic evidence.",
                    "Shared molecular features, including pseudogenes and retroviral insertions, are hard to explain by independent convergence.",
                ],
                "answer": "The molecular similarity is one independent line of evidence for a relatively recent shared ancestor.",
            },
        ],
        "formulas": [
            "Homology: similarity due to common ancestry.",
            "Analogy: similarity due to convergent evolution, not close ancestry.",
            "Transitional forms have mosaic traits near branch points.",
            "Biogeography links related species to geography and geological history.",
            "Molecular differences accumulate over time and can be calibrated as clocks.",
            "Consilience: independent lines of evidence converge on common descent.",
        ],
    },
]

QUESTIONS += [
    mc(
        "evid-homology",
        EVID,
        "The similar bone arrangement in human arms, bat wings, and whale flippers is an example of:",
        ["Homology", "Analogy", "Convergent evolution", "Genetic drift"],
        0,
        "These structures share a common developmental origin and bone pattern, so they are homologous.",
    ),
    mc(
        "evid-analogy",
        EVID,
        "Bird wings and insect wings are best described as:",
        ["Homologous structures", "Analogous structures", "Vestigial structures", "Identical structures"],
        1,
        "They have similar functions but different origins. This is analogy produced by convergent evolution.",
    ),
    mc(
        "evid-fossil",
        EVID,
        "A transitional fossil is one that:",
        [
            "Shows no change from older species",
            "Has a mix of traits from different groups and helps document a transition",
            "Is the direct ancestor of every living species",
            "Proves evolution happened in a single step",
        ],
        1,
        "Transitional forms have mosaic features that help trace evolutionary transitions, such as fish-to-tetrapod or land-to-whale changes.",
    ),
    mc(
        "evid-biogeography",
        EVID,
        "Species on an isolated island often resemble species on the nearest mainland. This pattern is best explained by:",
        [
            "Independent creation on the island",
            "Ancestors dispersing from the mainland and then diversifying",
            "Convergent evolution with unrelated island species",
            "The island being older than Earth",
        ],
        1,
        "Island species commonly descend from mainland colonists that later diversify in isolation, a biogeographic pattern consistent with evolution.",
    ),
    typed(
        "evid-molecular",
        EVID,
        "About what percentage of aligned human and chimpanzee DNA sequence is identical? (Enter a number.)",
        "98.8",
        "Aligned human and chimpanzee sequences are roughly 98.8% identical. The exact value depends on what is counted, but the close similarity supports a recent shared ancestor.",
        accept=["98", "99", "98.8%", "about 99"],
    ),
    mc(
        "evid-vestigial",
        EVID,
        "Which is an example of a vestigial structure?",
        [
            "A bat's wing",
            "A whale's pelvic bones",
            "A human's heart",
            "A bird's beak",
        ],
        1,
        "Whale pelvic bones are reduced remnants of hind-limb structures from ancestral tetrapods.",
    ),
    mc(
        "evid-direct",
        EVID,
        "Antibiotic resistance in bacteria is important as evidence because it:",
        [
            "Shows evolution only happens in the distant past",
            "Is directly observable evolution in real time",
            "Proves bacteria choose to become resistant",
            "Shows that mutations are always beneficial",
        ],
        1,
        "Resistance evolves by selection on pre-existing variation, and it can be observed and measured in real time.",
    ),
    mc(
        "evid-consilience",
        EVID,
        "What does it mean that evidence for evolution is consilient?",
        [
            "Only one type of evidence matters",
            "Independent lines of evidence converge on the same conclusion",
            "All scientists agree on every detail",
            "The evidence is based on a single experiment",
        ],
        1,
        "Consilience means multiple independent lines of evidence, such as fossils, anatomy, biogeography, and molecular data, all support common descent.",
    ),
]

MODULES += [
    {
        "id": "variation",
        "title": "Variation, Mutation, and Heredity",
        "category": VAR,
        "sections": [
            (
                "Where genetic variation comes from",
                """Evolution needs variation. The ultimate source of new alleles is mutation. Recombination
during meiosis, independent assortment of chromosomes, and sexual reproduction shuffle
existing alleles into new combinations. Gene flow can also bring new alleles into a
population.

Mutation is random with respect to fitness. A mutation is not more likely to occur
because an organism needs it. Most mutations are neutral or harmful; beneficial
mutations are rare, but selection can increase their frequency when they occur.""",
            ),
            (
                "Mutation and genome change",
                """Mutations include point mutations, insertions, deletions, duplications, and larger
chromosomal changes. Gene duplication can create new gene copies that may later take on
new functions. Whole-genome duplication is especially important in plant evolution.

Mutations can affect phenotype in many ways. Some change protein sequence, some alter
when or where a gene is expressed, and many have little or no effect. Mutation supplies
the raw material for evolution, but mutation alone is usually a weak evolutionary force.""",
            ),
            (
                "Genes, environment, and phenotype",
                """Phenotype is the observable trait. It results from genotype, environment, and their
interactions. A genotype produces different phenotypes in different environments; the
range of possible phenotypes is sometimes called the reaction norm.

Many traits are polygenic, influenced by many genes, and also affected by environment.
Height, skin color, and many behaviors are examples. Dominance and epistasis can make
the relationship between genotype and phenotype complex.

Evolution changes inherited variation. Environmental change can alter which phenotypes
are favored, but it does not directly rewrite DNA to suit an organism's needs.""",
            ),
            (
                "Heritability",
                """Heritability measures the proportion of phenotypic variation in a population that is
due to genetic variation under the conditions studied. It is often written as
h^2 = V_G / V_P, where V_G is genetic variance and V_P is total phenotypic variance.

Heritability is not a measure of how much of an individual's trait is "genetic." It is
a property of a population in a particular environment. A trait can have high
heritability in one environment and low heritability in another. High heritability does
not mean a trait cannot change; it means genetic differences contribute substantially
to the variation observed in that population.""",
            ),
        ],
        "examples": [
            {
                "problem": "A bacterial population is exposed to an antibiotic. A resistant mutant survives and reproduces. Did the antibiotic cause the resistance mutation?",
                "steps": [
                    "Mutations occur spontaneously and randomly with respect to need.",
                    "The antibiotic does not create the resistance allele; it changes which alleles are favored.",
                    "Selection increases the frequency of resistant bacteria that already existed or arose during the exposure.",
                ],
                "answer": "No. The antibiotic selected existing resistant variants; it did not cause a need-based mutation.",
            },
            {
                "problem": "A study finds that height has a heritability of about 0.8 in a well-nourished population. Does this mean 80% of an individual's height is genetic and 20% environmental?",
                "steps": [
                    "Heritability describes variation within a population, not the composition of an individual.",
                    "It compares genetic variance with total phenotypic variance in the studied environment.",
                    "In a different environment, or with different amounts of environmental variation, the estimate can change.",
                ],
                "answer": "No. Heritability is a population-level proportion of variance, not an individual-level percentage.",
            },
            {
                "problem": "How does sexual reproduction create new combinations of alleles?",
                "steps": [
                    "Crossing over during meiosis exchanges segments between homologous chromosomes.",
                    "Independent assortment randomly aligns maternal and paternal chromosomes.",
                    "Fertilization combines gametes from two parents.",
                ],
                "answer": "Recombination, independent assortment, and fertilization shuffle existing alleles into new combinations.",
            },
        ],
        "formulas": [
            "Mutation is the ultimate source of new alleles.",
            "Mutation is random with respect to fitness.",
            "Phenotype = genotype + environment + interactions.",
            "Heritability h^2 = V_G / V_P in a specified population and environment.",
            "Recombination and independent assortment create new allele combinations.",
            "Most mutations are neutral or harmful; beneficial mutations are rare.",
        ],
    },
]

QUESTIONS += [
    mc(
        "var-mutation-source",
        VAR,
        "What is the ultimate source of new alleles in a population?",
        ["Natural selection", "Mutation", "Genetic drift", "Gene flow"],
        1,
        "Mutation creates new alleles. Selection, drift, and gene flow change allele frequencies but do not create new alleles from scratch.",
    ),
    mc(
        "var-random",
        VAR,
        "What does it mean that mutations are random with respect to fitness?",
        [
            "Mutations always reduce fitness",
            "Mutations occur without regard to whether they will be helpful",
            "Mutations occur only when an organism needs them",
            "Mutations are equally likely to help or harm in every environment",
        ],
        1,
        "Mutations arise independently of an organism's needs. Selection then determines whether they spread, not the mutation process itself.",
    ),
    mc(
        "var-heritability",
        VAR,
        "Heritability measures:",
        [
            "The proportion of an individual's trait that is genetic",
            "The proportion of phenotypic variation in a population due to genetic variation",
            "How likely a trait is to mutate",
            "How many genes control a trait",
        ],
        1,
        "Heritability is a population-level statistic: the fraction of phenotypic variance attributable to genetic variance in a given environment.",
    ),
    mc(
        "var-genotype-environment",
        VAR,
        "Two plants with the same genotype grow to different heights in different soils. This shows that:",
        [
            "The genotype is irrelevant",
            "Phenotype depends on both genotype and environment",
            "Height is not heritable",
            "The plants must have different genes",
        ],
        1,
        "Phenotype results from genotype, environment, and their interaction. The same genotype can produce different phenotypes in different conditions.",
    ),
    mc(
        "var-recombination",
        VAR,
        "Which process creates new combinations of existing alleles during meiosis?",
        ["Mutation only", "Crossing over and independent assortment", "Genetic drift", "Natural selection"],
        1,
        "Crossing over and independent assortment shuffle alleles into new combinations. Mutation creates new alleles themselves.",
    ),
    mc(
        "var-neutral",
        VAR,
        "Most mutations are:",
        [
            "Strongly beneficial",
            "Neutral or harmful",
            "Purposefully directed toward a need",
            "Impossible to inherit",
        ],
        1,
        "Most mutations have little effect or are harmful. Beneficial mutations are rare, but selection can increase their frequency when they occur.",
    ),
    mc(
        "var-polygenic",
        VAR,
        "A polygenic trait is one that is:",
        [
            "Controlled by a single gene",
            "Influenced by many genes",
            "Not affected by the environment",
            "Always dominant",
        ],
        1,
        "Polygenic traits are influenced by many genes, often with continuous variation, and are usually also affected by environment.",
    ),
    typed(
        "var-heritability-value",
        VAR,
        "If h^2 = 0.6, what proportion of phenotypic variance is due to genetic variance? (Enter a decimal.)",
        "0.6",
        "Heritability is the genetic share of phenotypic variance in the studied population: 0.6, or 60%.",
        accept=["60%", ".6", "0.60", "60"],
    ),
]

MODULES += [
    {
        "id": "selection",
        "title": "Natural Selection and Adaptation",
        "category": SEL,
        "sections": [
            (
                "How natural selection works",
                """Natural selection requires three conditions:

  Variation: individuals differ in heritable traits.
  Heritability: those differences are at least partly inherited.
  Differential reproductive success: some variants leave more offspring than others.

Selection acts on phenotypes, but evolution happens when allele frequencies change
across generations. Selection is not conscious or goal-directed. It is a statistical
consequence of differences in survival and reproduction.

A trait can be favored in one environment and disfavored in another. Fitness is always
relative to the current environment and to other individuals in the population.""",
            ),
            (
                "Modes of selection",
                """Directional selection favors one extreme of a trait distribution. A population may
shift toward larger body size, darker color, or stronger resistance.

Stabilizing selection favors intermediate phenotypes and reduces extremes. Human birth
weight is a classic example: very small and very large babies have higher mortality
risks in many settings.

Disruptive selection favors both extremes and can split a population into different
phenotypes. It can contribute to speciation if assortative mating also evolves.

Artificial selection is selection by humans for desired traits. Sexual selection is
selection caused by variation in mating success. Kin selection favors traits that
increase the reproductive success of relatives, helping explain some altruistic
behaviors.""",
            ),
            (
                "Adaptation and constraint",
                """An adaptation is a trait that increases fitness in a particular environment and has
been shaped by selection. Not every trait is an adaptation; some are byproducts,
neutral features, or results of genetic drift.

Evolution does not produce perfect designs. Historical constraints, developmental
limits, trade-offs, and conflicting selection pressures all matter. A trait that is
useful for one function may be less useful for another.

Exaptation occurs when a trait that evolved for one function is later co-opted for a
different function. Feathers, for example, likely originated before flight and were
later important for flight.""",
            ),
            (
                "Selection versus genetic drift",
                """Selection is nonrandom with respect to fitness: beneficial heritable variants tend
to increase. Genetic drift is random with respect to fitness: allele frequencies change
because of chance sampling, especially in small populations.

Drift can cause harmful alleles to spread or beneficial alleles to be lost. It can
overwhelm weak selection in small populations. Gene flow can also introduce alleles or
prevent populations from diverging.

In real populations, selection, drift, mutation, gene flow, and mating patterns act
together. Evolution is often the outcome of several mechanisms rather than one alone.""",
            ),
        ],
        "examples": [
            {
                "problem": "During industrialization, dark peppered moths became more common in some polluted areas. Explain this in terms of selection.",
                "steps": [
                    "Moths varied in inherited color.",
                    "Soot-darkened tree trunks made light moths more visible to predators, while dark moths were better camouflaged.",
                    "Dark moths survived and reproduced at higher rates, so alleles for dark color increased.",
                ],
                "answer": "Directional selection favored dark moths in polluted environments.",
            },
            {
                "problem": "Why does stopping unnecessary antibiotic use help slow resistance?",
                "steps": [
                    "Antibiotics kill susceptible bacteria and favor resistant variants.",
                    "Reducing unnecessary exposure lowers the advantage of resistance.",
                    "Using the right drug, dose, and duration when antibiotics are needed also reduces opportunities for resistance to spread.",
                ],
                "answer": "Less selection pressure means resistant variants spread more slowly.",
            },
            {
                "problem": "Human birth weight shows stabilizing selection. What pattern would you expect?",
                "steps": [
                    "Very low birth weight is associated with higher infant mortality.",
                    "Very high birth weight can increase complications during birth.",
                    "Intermediate birth weights tend to have the highest survival in the observed populations.",
                ],
                "answer": "Both extremes are selected against, so the population stays near an intermediate optimum.",
            },
        ],
        "formulas": [
            "Selection needs heritable variation and differential reproductive success.",
            "Directional selection shifts the mean; stabilizing selection reduces extremes; disruptive selection favors both extremes.",
            "Fitness is relative reproductive success in the current environment.",
            "Selection acts on existing variation; it does not create need-based mutations.",
            "Adaptations are often compromises shaped by history and trade-offs.",
            "Drift is random; selection is nonrandom with respect to fitness.",
        ],
    },
]

QUESTIONS += [
    mc(
        "sel-conditions",
        SEL,
        "Which set of conditions is required for natural selection?",
        [
            "Variation, heritability, and differential reproductive success",
            "Mutation, migration, and random mating only",
            "A large population and no environmental change",
            "Conscious effort by organisms to adapt",
        ],
        0,
        "Natural selection requires heritable variation and differences in reproductive success. Without inheritance, selection cannot change the next generation.",
    ),
    mc(
        "sel-directional",
        SEL,
        "A population of beetles becomes darker over many generations because darker beetles are better camouflaged. This is:",
        ["Stabilizing selection", "Directional selection", "Disruptive selection", "Genetic drift"],
        1,
        "Directional selection favors one extreme and shifts the population mean toward darker color.",
    ),
    mc(
        "sel-stabilizing",
        SEL,
        "Stabilizing selection tends to:",
        [
            "Shift a trait toward one extreme",
            "Favor intermediate phenotypes and reduce extremes",
            "Favor both extremes equally",
            "Eliminate all genetic variation",
        ],
        1,
        "Stabilizing selection maintains an intermediate optimum by selecting against extreme phenotypes.",
    ),
    mc(
        "sel-disruptive",
        SEL,
        "Disruptive selection is best described as:",
        [
            "Favoring the average phenotype",
            "Favoring both extremes over intermediate phenotypes",
            "Random change in allele frequencies",
            "Selection caused only by human breeders",
        ],
        1,
        "Disruptive selection favors extremes and can contribute to divergence and speciation when mating also becomes assortative.",
    ),
    mc(
        "sel-fitness",
        SEL,
        "Which individual has the highest evolutionary fitness?",
        [
            "The strongest individual, regardless of offspring",
            "The longest-lived individual",
            "The individual that leaves the most surviving offspring",
            "The largest individual",
        ],
        2,
        "Fitness is measured by relative contribution to future generations, not strength, size, or lifespan alone.",
    ),
    mc(
        "sel-adaptation",
        SEL,
        "An adaptation is best defined as:",
        [
            "Any trait an organism has",
            "A trait shaped by selection that increases fitness in a given environment",
            "A trait acquired during an individual's lifetime",
            "A random mutation with no function",
        ],
        1,
        "Adaptations are heritable traits shaped by selection because they improved fitness in a particular environment. Not every trait is an adaptation.",
    ),
    mc(
        "sel-sexual",
        SEL,
        "A peacock's large tail may make it more visible to predators, yet it can spread because it improves mating success. This is an example of:",
        ["Stabilizing selection", "Sexual selection", "Genetic drift", "Gene flow"],
        1,
        "Sexual selection acts through differences in mating success. It can favor traits that reduce survival if the mating benefit is large enough.",
    ),
    mc(
        "sel-drift",
        SEL,
        "How does genetic drift differ from natural selection?",
        [
            "Drift is nonrandom with respect to fitness; selection is random",
            "Drift is random with respect to fitness; selection is nonrandom",
            "Drift only occurs in large populations",
            "Drift creates new alleles",
        ],
        1,
        "Drift changes allele frequencies by chance. Selection changes them because some heritable variants leave more offspring.",
    ),
]

MODULES += [
    {
        "id": "population-genetics",
        "title": "Population Genetics and Microevolution",
        "category": POP,
        "sections": [
            (
                "Allele frequencies and the gene pool",
                """A population's gene pool is the collection of alleles in its members. For a single
gene with two alleles, A and a, we can write the frequency of A as p and the frequency
of a as q. If these are the only alleles, p + q = 1.

Microevolution is change in allele or genotype frequencies within a population over
time. It can be caused by mutation, selection, drift, gene flow, and nonrandom mating.

Allele frequencies describe the population, not any one individual. An individual has
a genotype; a population has allele frequencies.""",
            ),
            (
                "Hardy-Weinberg equilibrium",
                """The Hardy-Weinberg principle predicts genotype frequencies from allele frequencies
when a population is not evolving. For two alleles:

  p + q = 1
  p^2 + 2pq + q^2 = 1

Here p^2 is the expected frequency of AA, 2pq is the expected frequency of Aa, and q^2
is the expected frequency of aa.

The assumptions are: no mutation, no selection, no gene flow, no genetic drift, and
random mating. Real populations rarely meet all assumptions exactly. Hardy-Weinberg is
a null model: deviations can reveal that evolution or nonrandom mating is occurring.""",
            ),
            (
                "Genetic drift",
                """Genetic drift is random change in allele frequencies due to sampling error. It is
strongest in small populations. Drift can cause alleles to become fixed (frequency 1)
or lost (frequency 0).

A population bottleneck occurs when a population shrinks sharply, reducing genetic
diversity. Even if the population later recovers, the bottleneck can leave a lasting
signature.

The founder effect occurs when a small group colonizes a new area. The new population
may have allele frequencies that differ from the source population simply because of
which individuals happened to arrive.""",
            ),
            (
                "Gene flow and nonrandom mating",
                """Gene flow is the movement of alleles between populations through migration and
reproduction. It tends to reduce genetic differences among populations and can
introduce new alleles.

Nonrandom mating changes genotype frequencies without necessarily changing allele
frequencies. Inbreeding increases homozygosity. Assortative mating, where similar
phenotypes mate more often than expected, can also change genotype frequencies and
contribute to divergence.

Gene flow and nonrandom mating interact with selection and drift. For example, strong
gene flow can prevent local adaptation, while inbreeding can expose harmful recessive
alleles.""",
            ),
        ],
        "examples": [
            {
                "problem": "A population has 100 individuals, so there are 200 alleles for a gene. If 60 of those alleles are A, what are p and q?",
                "steps": [
                    "p is the frequency of allele A: 60 / 200 = 0.3.",
                    "q is the frequency of the other allele: 1 - 0.3 = 0.7.",
                ],
                "answer": "p = 0.3 and q = 0.7.",
            },
            {
                "problem": "If p = 0.6 and q = 0.4, what is the expected frequency of heterozygotes under Hardy-Weinberg?",
                "steps": [
                    "Heterozygote frequency is 2pq.",
                    "2 x 0.6 x 0.4 = 0.48.",
                ],
                "answer": "The expected heterozygote frequency is 0.48, or 48%.",
            },
            {
                "problem": "A few birds are blown to a remote island and start a new population. Why might this new population have allele frequencies different from the mainland?",
                "steps": [
                    "The colonists are a small, nonrepresentative sample of the mainland population.",
                    "Chance decides which alleles the founders carry.",
                    "The founder effect can produce different allele frequencies even without selection.",
                ],
                "answer": "The founder effect causes random differences due to the small founding sample.",
            },
        ],
        "formulas": [
            "For two alleles: p + q = 1.",
            "Hardy-Weinberg genotypes: p^2 + 2pq + q^2 = 1.",
            "Hardy-Weinberg assumptions: no mutation, selection, drift, or gene flow; random mating.",
            "Drift is random and strongest in small populations.",
            "Bottlenecks and founder events reduce diversity or change allele frequencies by chance.",
            "Gene flow reduces differences between populations.",
        ],
    },
]

QUESTIONS += [
    typed(
        "pop-q",
        POP,
        "If p = 0.7 for a two-allele gene, what is q? (Enter a decimal.)",
        "0.3",
        "Because p + q = 1, q = 1 - 0.7 = 0.3.",
        accept=[".3", "30%", "0.30"],
    ),
    typed(
        "pop-het",
        POP,
        "If p = 0.6 and q = 0.4, what is the expected heterozygote frequency under Hardy-Weinberg? (Enter a decimal.)",
        "0.48",
        "The heterozygote frequency is 2pq = 2 x 0.6 x 0.4 = 0.48.",
        accept=[".48", "48%", "0.480"],
    ),
    mc(
        "pop-hw-conditions",
        POP,
        "Which condition is part of the Hardy-Weinberg assumptions?",
        [
            "Strong natural selection",
            "Small population size",
            "Random mating",
            "High mutation rate",
        ],
        2,
        "Hardy-Weinberg assumes no mutation, no selection, no gene flow, no drift (large population), and random mating.",
    ),
    mc(
        "pop-drift",
        POP,
        "Genetic drift is strongest in:",
        ["Very large populations", "Small populations", "Populations with no mutation", "Populations with random mating only"],
        1,
        "Drift is sampling error in allele frequencies. Its effects are much stronger when the population is small.",
    ),
    mc(
        "pop-bottleneck",
        POP,
        "A population bottleneck is likely to:",
        [
            "Increase genetic diversity immediately",
            "Reduce genetic diversity and change allele frequencies by chance",
            "Prevent all future evolution",
            "Guarantee that the population becomes better adapted",
        ],
        1,
        "A sharp reduction in population size can randomly lose alleles, leaving reduced diversity even after the population recovers.",
    ),
    mc(
        "pop-founder",
        POP,
        "The founder effect occurs when:",
        [
            "A large population mixes freely with another",
            "A small group establishes a new population with a nonrepresentative sample of alleles",
            "Natural selection removes all harmful alleles",
            "Mutation rates increase sharply",
        ],
        1,
        "A small founding group carries only a subset of the source population's genetic variation, so chance differences can persist.",
    ),
    mc(
        "pop-gene-flow",
        POP,
        "Gene flow between two populations tends to:",
        [
            "Increase genetic differences between them",
            "Reduce genetic differences between them",
            "Always prevent evolution",
            "Create new alleles from scratch",
        ],
        1,
        "Migration and interbreeding move alleles between populations, making their allele frequencies more similar.",
    ),
    mc(
        "pop-inbreeding",
        POP,
        "Inbreeding primarily changes genotype frequencies by:",
        [
            "Increasing heterozygosity",
            "Increasing homozygosity",
            "Creating new alleles",
            "Eliminating all recessive alleles",
        ],
        1,
        "Inbreeding makes it more likely that two copies of an allele are identical by descent, increasing homozygosity and exposing harmful recessives.",
    ),
]

MODULES += [
    {
        "id": "speciation",
        "title": "Speciation and Macroevolution",
        "category": SPEC,
        "sections": [
            (
                "What is a species?",
                """A species is a human-defined category for a segment of a continuously branching
lineage. Different species concepts emphasize different criteria:

  Biological species concept: members can interbreed and produce fertile offspring,
  and are reproductively isolated from other groups.
  Morphological species concept: groups differ consistently in physical traits.
  Phylogenetic species concept: groups form distinct branches with shared ancestry.
  Ecological species concept: groups occupy distinct ecological niches.

Each concept has limits. The biological concept does not apply well to asexual
organisms or fossils. Morphological boundaries can be blurry. In practice, biologists
often use several lines of evidence together.""",
            ),
            (
                "Reproductive isolation",
                """Speciation requires reduced gene flow between populations, allowing them to diverge.
Reproductive barriers can be prezygotic or postzygotic.

Prezygotic barriers prevent fertilization: habitat isolation, temporal isolation,
behavioral isolation, mechanical isolation, and gametic incompatibility.

Postzygotic barriers act after fertilization: hybrid inviability, hybrid sterility, and
hybrid breakdown in later generations. Mules, the sterile offspring of horses and
donkeys, illustrate hybrid sterility.

Isolation can evolve gradually. Hybrid zones occur where diverging populations meet and
interbreed to some degree.""",
            ),
            (
                "Geography of speciation",
                """Allopatric speciation occurs when populations are geographically separated, such as
by a river, mountain range, or ocean. Reduced gene flow allows mutation, drift, and
selection to make the populations diverge. If reproductive isolation evolves, they
become separate species if they meet again.

Sympatric speciation occurs without complete geographic separation. Polyploidy can
create instant reproductive isolation, especially in plants. Host shifts, assortative
mating, and disruptive selection can also contribute.

Parapatric speciation occurs across a gradient with partial gene flow. Adaptive
radiation is rapid diversification from a common ancestor into many ecological niches,
as seen in Darwin's finches and some cichlid fishes.""",
            ),
            (
                "Macroevolution and extinction",
                """Macroevolution refers to patterns above the species level: the origin of major
groups, adaptive radiations, and mass extinctions. It is not a separate process from
microevolution; it is the long-term accumulation and sorting of changes in lineages.

Extinction is a normal part of life's history. Background extinction occurs continuously.
Mass extinctions are episodes of unusually severe biodiversity loss. The "Big Five"
mass extinctions include the end-Permian and end-Cretaceous events.

The Cambrian explosion was a period of rapid diversification of animal body plans.
Punctuated equilibrium proposes that lineages often show long periods of relative
stability interrupted by rapid change, while gradualism emphasizes slow cumulative
change. Both patterns can occur.""",
            ),
        ],
        "examples": [
            {
                "problem": "A river changes course and separates a population of rodents into two groups. How could this lead to speciation?",
                "steps": [
                    "The river reduces gene flow between the two groups.",
                    "Each group experiences different mutations, drift, and selection.",
                    "Over time, reproductive barriers may evolve, such as different mating signals or hybrid inviability.",
                ],
                "answer": "Geographic separation can initiate allopatric speciation if reproductive isolation evolves.",
            },
            {
                "problem": "A plant undergoes polyploidy and can no longer interbreed with its diploid relatives. What kind of speciation is this?",
                "steps": [
                    "The new polyploid has a different chromosome number.",
                    "It can reproduce with other polyploids but not successfully with the diploid population.",
                    "Reproductive isolation arises without geographic separation.",
                ],
                "answer": "This is sympatric speciation caused by polyploidy.",
            },
            {
                "problem": "Why are adaptive radiations common after a mass extinction?",
                "steps": [
                    "Many species disappear, leaving vacant ecological roles.",
                    "Surviving lineages can diversify into those open niches.",
                    "Selection and isolation can produce many new species relatively quickly.",
                ],
                "answer": "Mass extinctions create ecological opportunities that surviving lineages can exploit.",
            },
        ],
        "formulas": [
            "Speciation is the evolution of reproductive isolation.",
            "Prezygotic barriers prevent fertilization; postzygotic barriers reduce hybrid fitness.",
            "Allopatric speciation involves geographic separation; sympatric speciation does not.",
            "Polyploidy can cause instant reproductive isolation in plants.",
            "Adaptive radiation is rapid diversification into many niches.",
            "Macroevolution is microevolution plus speciation, extinction, and long-term sorting.",
        ],
    },
]

QUESTIONS += [
    mc(
        "spec-biological",
        SPEC,
        "The biological species concept defines a species as a group whose members:",
        [
            "Look identical",
            "Can interbreed and produce fertile offspring, and are reproductively isolated from other groups",
            "Live in the same habitat",
            "Have the same number of chromosomes",
        ],
        1,
        "The biological species concept emphasizes reproductive compatibility and isolation. It has limits for asexual organisms and fossils.",
    ),
    mc(
        "spec-prezygotic",
        SPEC,
        "Which is a prezygotic reproductive barrier?",
        [
            "Hybrid sterility",
            "Hybrid inviability",
            "Different mating seasons",
            "Hybrid breakdown in later generations",
        ],
        2,
        "Different mating seasons prevent fertilization from occurring, so this is a prezygotic barrier. The other options act after fertilization.",
    ),
    mc(
        "spec-postzygotic",
        SPEC,
        "A mule is usually sterile. This is an example of:",
        ["A prezygotic barrier", "A postzygotic barrier", "Geographic isolation", "Polyploidy"],
        1,
        "The hybrid forms, but it cannot produce fertile offspring. Hybrid sterility is a postzygotic barrier.",
    ),
    mc(
        "spec-allopatric",
        SPEC,
        "Allopatric speciation occurs when:",
        [
            "Populations diverge while in the same area with free gene flow",
            "Populations are geographically separated and diverge",
            "A single individual mutates into a new species",
            "Two species fuse into one",
        ],
        1,
        "Allopatric means 'different homeland.' Geographic separation reduces gene flow and allows divergence.",
    ),
    mc(
        "spec-sympatric",
        SPEC,
        "Sympatric speciation occurs:",
        [
            "Only after geographic separation",
            "Without complete geographic separation",
            "Only in animals",
            "Only when populations merge",
        ],
        1,
        "Sympatric speciation happens in the same geographic area, often through polyploidy, host shifts, or assortative mating.",
    ),
    mc(
        "spec-polyploidy",
        SPEC,
        "Polyploidy is especially important in plant speciation because it can:",
        [
            "Prevent all mutations",
            "Create instant reproductive isolation from diploid relatives",
            "Make plants asexual permanently",
            "Eliminate genetic variation",
        ],
        1,
        "A polyploid has extra chromosome sets and often cannot produce fertile offspring with diploid relatives, creating rapid reproductive isolation.",
    ),
    mc(
        "spec-adaptive",
        SPEC,
        "Adaptive radiation is best described as:",
        [
            "A single species going extinct",
            "Rapid diversification of one lineage into many ecological niches",
            "Random change in allele frequencies",
            "Movement of alleles between populations",
        ],
        1,
        "Adaptive radiation produces many descendant species adapted to different niches, often after colonization or extinction opens opportunities.",
    ),
    typed(
        "spec-mass-extinction",
        SPEC,
        "How many major mass extinctions are traditionally called the 'Big Five'? (Enter a number.)",
        "5",
        "The Big Five mass extinctions occurred at the ends of the Ordovician, Devonian, Permian, Triassic, and Cretaceous periods.",
        accept=["five", "5.0"],
    ),
]

MODULES += [
    {
        "id": "phylogenetics",
        "title": "Phylogenetics and the Tree of Life",
        "category": PHYLO,
        "sections": [
            (
                "Reading phylogenetic trees",
                """A phylogenetic tree shows hypothesized evolutionary relationships. Tips represent taxa
(living or extinct). Nodes represent common ancestors. Branches represent lineages over
time. The root is the most recent common ancestor of all taxa in the tree.

Tree shape can be rotated at any node without changing relationships. A tree does not
show a "main line" of progress, and living species at the tips are all equally modern.
Extinct lineages can branch off anywhere.

The order of tips from left to right is arbitrary. What matters is the pattern of
branching: which taxa share a more recent common ancestor.""",
            ),
            (
                "Homology, analogy, and clades",
                """Cladistics groups organisms by shared derived traits that reflect common ancestry.
A monophyletic group, or clade, includes an ancestor and all of its descendants. A
paraphyletic group includes an ancestor but excludes some descendants; for example,
"reptiles" excluding birds is paraphyletic because birds are descended from a reptile
ancestor.

Homology is similarity due to shared ancestry. Analogy is similarity due to convergent
evolution. Distinguishing the two is essential because analogous traits can mislead
classification.

Parsimony favors the tree requiring the fewest evolutionary changes, but modern
phylogenetics uses statistical models of sequence evolution as well.""",
            ),
            (
                "Molecular phylogenetics",
                """Molecular phylogenetics compares DNA, RNA, or protein sequences. Species that share
more recent common ancestors tend to have more similar sequences. Molecular data can
resolve relationships that anatomy cannot, especially among microorganisms.

A molecular clock uses the rate at which sequences accumulate differences to estimate
divergence times. Clocks must be calibrated with fossils or geological events because
mutation rates vary among lineages and genes.

Horizontal gene transfer moves genes between lineages, especially in bacteria. It can
complicate early tree-of-life reconstructions and shows that evolution is not always
strictly tree-like.""",
            ),
            (
                "The tree of life and common misconceptions",
                """The widely used tree of life divides cellular life into three domains: Bacteria,
Archaea, and Eukarya. Eukaryotes include plants, animals, fungi, and protists. Archaea
and eukaryotes share some features, and the deepest relationships remain an active area
of research.

LUCA, the last universal common ancestor, is the most recent population from which all
living cellular lineages descend. LUCA was not the first life-form; it was a population
that already had a long evolutionary history.

Common misconceptions include the idea that some living organisms are "primitive" or
"unchanged." Every living lineage has been evolving for the same amount of time, and
"primitive" traits are relative descriptions, not a measure of worth or progress.""",
            ),
        ],
        "examples": [
            {
                "problem": "A tree shows (A, (B, C)). If you rotate the branch leading to B and C, does the relationship between A and B change?",
                "steps": [
                    "Rotation changes the visual order of branches at a node.",
                    "It does not change which taxa share a more recent common ancestor.",
                    "B and C remain each other's closest relatives in this tree.",
                ],
                "answer": "No. Rotating a node does not change the evolutionary relationships.",
            },
            {
                "problem": "Birds are descended from a dinosaur ancestor. Why is a group called 'reptiles' that excludes birds paraphyletic?",
                "steps": [
                    "The group includes the common ancestor of reptiles and birds.",
                    "It excludes birds, which are descendants of that ancestor.",
                    "A monophyletic group must include the ancestor and all descendants.",
                ],
                "answer": "Excluding birds makes 'reptiles' paraphyletic rather than a true clade.",
            },
            {
                "problem": "How is a molecular clock calibrated?",
                "steps": [
                    "Researchers estimate sequence differences between lineages.",
                    "They use fossils or known geological events with reliable dates to estimate the rate of change.",
                    "They apply that rate to other lineages, recognizing that rates can vary.",
                ],
                "answer": "A molecular clock is calibrated against independently dated events and then used to estimate divergence times.",
            },
        ],
        "formulas": [
            "Tips = taxa; nodes = common ancestors; branches = lineages.",
            "Rotating a node does not change relationships.",
            "A clade is an ancestor plus all descendants.",
            "Homology reflects common ancestry; analogy reflects convergence.",
            "Molecular clocks estimate divergence times but require calibration.",
            "Cellular life: Bacteria, Archaea, Eukarya; LUCA is the last universal common ancestor.",
        ],
    },
]

QUESTIONS += [
    mc(
        "phylo-node",
        PHYLO,
        "In a phylogenetic tree, what does a node represent?",
        [
            "A living species only",
            "A common ancestor of the lineages descending from it",
            "A period with no evolution",
            "A trait shared by all organisms",
        ],
        1,
        "Nodes represent ancestral populations where lineages split. Tips represent the taxa being compared.",
    ),
    mc(
        "phylo-rotate",
        PHYLO,
        "Rotating the branches at a node in a phylogenetic tree:",
        [
            "Changes the evolutionary relationships",
            "Does not change the evolutionary relationships",
            "Makes the tree invalid",
            "Changes the root of the tree",
        ],
        1,
        "Rotating branches is only a visual change. The branching pattern, and therefore the relationships, stays the same.",
    ),
    mc(
        "phylo-monophyletic",
        PHYLO,
        "A monophyletic group (clade) includes:",
        [
            "An ancestor and some of its descendants",
            "An ancestor and all of its descendants",
            "Only living species",
            "Organisms that look similar but are unrelated",
        ],
        1,
        "Monophyletic groups are complete branches of the tree: an ancestor plus all descendants.",
    ),
    mc(
        "phylo-homology",
        PHYLO,
        "Which is the best evidence for grouping two species in the same clade?",
        [
            "They live in the same habitat",
            "They share derived traits inherited from a common ancestor",
            "They have similar body sizes",
            "They both have wings",
        ],
        1,
        "Clades are based on shared ancestry, often inferred from shared derived traits or molecular similarities. Convergent traits can mislead.",
    ),
    mc(
        "phylo-analogy",
        PHYLO,
        "Convergent evolution can cause:",
        [
            "Homologous traits to disappear",
            "Analogous traits that look similar despite different ancestry",
            "All mutations to stop",
            "Species to become identical genetically",
        ],
        1,
        "Convergent evolution produces analogous traits: similar solutions to similar problems in unrelated lineages.",
    ),
    mc(
        "phylo-clock",
        PHYLO,
        "A molecular clock is used to:",
        [
            "Measure an organism's lifespan",
            "Estimate divergence times from genetic differences",
            "Determine an organism's diet",
            "Count the number of species in a habitat",
        ],
        1,
        "Molecular clocks estimate how long lineages have been diverging, based on the accumulation of genetic differences and calibration.",
    ),
    mc(
        "phylo-domains",
        PHYLO,
        "The three domains of cellular life are:",
        [
            "Plants, animals, and fungi",
            "Bacteria, Archaea, and Eukarya",
            "Prokaryotes, eukaryotes, and viruses",
            "Vertebrates, invertebrates, and plants",
        ],
        1,
        "Cellular life is divided into Bacteria, Archaea, and Eukarya. Viruses are not cellular organisms.",
    ),
    mc(
        "phylo-luca",
        PHYLO,
        "LUCA is best described as:",
        [
            "The first living organism ever",
            "The last universal common ancestor of all living cellular lineages",
            "The oldest fossil ever found",
            "A modern bacterium",
        ],
        1,
        "LUCA is the most recent population from which all living cellular lineages descend. It was not the first life-form.",
    ),
]

MODULES += [
    {
        "id": "human-applied",
        "title": "Human Evolution and Applied Evolution",
        "category": HUM,
        "sections": [
            (
                "Hominin evolution",
                """Humans are primates and are nested within the ape branch of the tree of life. The
lineage leading to modern humans split from the lineage leading to modern chimpanzees
and bonobos roughly 6 to 7 million years ago. Modern chimpanzees are not ancestral to
humans; they are our closest living relatives.

Early hominins such as Australopithecus show bipedalism, which appears early in the
fossil record. Later Homo species show larger brains, more complex tool use, and other
changes. Human evolution was bushy, with multiple coexisting species, not a single
linear march from ape to human.

Neanderthals and Denisovans were close relatives of modern humans. Many living people
carry small amounts of Neanderthal or Denisovan DNA, showing that interbreeding occurred
as modern humans expanded across the world.""",
            ),
            (
                "Recent human evolution",
                """Human evolution has continued recently. Lactase persistence, the ability to digest
lactose as an adult, evolved through regulatory mutations that keep the lactase gene
active. It arose multiple times in different populations, an example of convergent
evolution associated with dairy farming.

Other recent adaptations include high-altitude tolerance in Tibetan and Andean
populations, immune-system variants, and changes in skin pigmentation. These traits
often reflect local environments and histories of migration and selection.

Human populations are genetically diverse and interconnected. Genetic variation is
distributed broadly across populations, and most variation is shared rather than
confined to one group.""",
            ),
            (
                "Applied evolution",
                """Evolutionary biology is directly useful in medicine, agriculture, and conservation.

Antibiotic resistance evolves by selection on bacteria. Stewardship, accurate
diagnosis, appropriate prescribing, and combination therapy can slow resistance.

Pesticide resistance evolves in insects and weeds. Vaccine escape and viral evolution
affect public health. Cancer can be viewed as somatic evolution within a body: cells
acquire mutations, compete, and sometimes resist treatment.

Conservation genetics uses evolutionary principles to manage small populations,
preserve genetic diversity, and reduce inbreeding. Agriculture uses artificial
selection and evolutionary thinking to breed crops and livestock.""",
            ),
            (
                "Evolution, science, and society",
                """Evolutionary theory describes how life changes; it does not prescribe moral or
political values. Social Darwinism and eugenics misused evolutionary ideas to justify
harmful policies and discrimination. Those abuses were not valid applications of
evolutionary science.

Science provides evidence about consequences and mechanisms, while values shape what
societies decide to do. Good policy requires both.

Understanding evolution supports biodiversity conservation, medicine, agriculture, and
public health. It also undermines harmful myths about fixed hierarchies among human
groups.""",
            ),
        ],
        "examples": [
            {
                "problem": "Why can taking antibiotics when they are not needed promote resistance?",
                "steps": [
                    "Antibiotics kill susceptible bacteria and give resistant variants an advantage.",
                    "Unnecessary use increases the number of exposures and the opportunities for resistant bacteria to spread.",
                    "Reducing unnecessary use lowers selection pressure and helps preserve antibiotic effectiveness.",
                ],
                "answer": "Unnecessary antibiotics increase selection for resistant bacteria, so stewardship slows resistance.",
            },
            {
                "problem": "Lactase persistence evolved independently in several dairying populations. What does this illustrate?",
                "steps": [
                    "Different mutations can produce a similar adaptive phenotype.",
                    "The same environmental pressure, adult milk consumption, favored those mutations.",
                    "Independent origins of similar traits are convergent evolution.",
                ],
                "answer": "It illustrates convergent evolution through different regulatory mutations.",
            },
            {
                "problem": "How is a tumor like an evolving population of cells?",
                "steps": [
                    "Cells acquire mutations, creating genetic variation.",
                    "Some variants divide faster or survive treatment better.",
                    "Those variants increase in frequency, and the tumor can become resistant to therapy.",
                ],
                "answer": "Tumors undergo somatic evolution: mutation plus selection among cell lineages.",
            },
        ],
        "formulas": [
            "Humans are apes and share a common ancestor with chimpanzees and bonobos.",
            "Bipedalism appears early in hominin evolution; brain expansion occurs later.",
            "Human evolution is branching, not a single linear progression.",
            "Recent human adaptations include lactase persistence and high-altitude tolerance.",
            "Applied evolution informs medicine, agriculture, and conservation.",
            "Evolutionary science describes mechanisms; it does not dictate moral values.",
        ],
    },
]

QUESTIONS += [
    mc(
        "hum-common",
        HUM,
        "Which statement about human evolution is most accurate?",
        [
            "Humans evolved directly from modern chimpanzees",
            "Humans and chimpanzees share a common ancestor that lived millions of years ago",
            "Chimpanzees have stopped evolving",
            "Humans are not primates",
        ],
        1,
        "Humans and chimpanzees are sister lineages that share an older common ancestor. Modern chimpanzees have continued evolving since the split.",
    ),
    mc(
        "hum-bipedalism",
        HUM,
        "Bipedalism in hominins is important because it:",
        [
            "Evolved only after large brains",
            "Appears early in the hominin fossil record",
            "Is unique to modern humans",
            "Has no relationship to anatomy",
        ],
        1,
        "Fossils such as Australopithecus show bipedal anatomy before major brain expansion, so bipedalism appears early in hominin evolution.",
    ),
    mc(
        "hum-neanderthal",
        HUM,
        "What does the presence of Neanderthal DNA in many living humans indicate?",
        [
            "Neanderthals are direct ancestors of all humans",
            "Modern humans and Neanderthals interbred at some points",
            "Neanderthals never existed",
            "Neanderthals were not related to humans",
        ],
        1,
        "Small amounts of Neanderthal DNA in many living people show that interbreeding occurred as modern humans expanded.",
    ),
    mc(
        "hum-lactase",
        HUM,
        "Lactase persistence in adults is an example of:",
        [
            "A trait with no genetic basis",
            "Recent adaptation involving regulatory mutations",
            "A trait that evolved only once in one population",
            "A trait that prevents all lactose digestion",
        ],
        1,
        "Regulatory mutations keep lactase active in adulthood. The trait evolved multiple times in different dairying populations, illustrating convergent evolution.",
    ),
    mc(
        "hum-antibiotic",
        HUM,
        "Which practice best helps slow the evolution of antibiotic resistance?",
        [
            "Using antibiotics for every mild infection",
            "Using antibiotics only when appropriate and as prescribed",
            "Sharing leftover antibiotics with others",
            "Stopping treatment early when symptoms improve",
        ],
        1,
        "Appropriate use reduces unnecessary selection for resistant bacteria. Stewardship, accurate diagnosis, and completing prescribed courses when indicated all help.",
    ),
    mc(
        "hum-cancer",
        HUM,
        "Cancer can be described as somatic evolution because:",
        [
            "Tumors are always inherited",
            "Cells acquire mutations and some variants outcompete others",
            "Cancer cells do not divide",
            "All cancer cells are genetically identical",
        ],
        1,
        "Within a body, cells acquire mutations, creating variation. Selection can favor faster-growing or treatment-resistant cell lineages.",
    ),
    mc(
        "hum-social-darwinism",
        HUM,
        "Social Darwinism and eugenics are best described as:",
        [
            "Valid applications of evolutionary biology",
            "Misuses of evolutionary ideas to justify harmful social policies",
            "The same as natural selection",
            "Evidence that evolution is false",
        ],
        1,
        "These movements misused evolutionary language to justify discrimination and coercion. Evolutionary science does not prescribe moral or political values.",
    ),
    mc(
        "hum-conservation",
        HUM,
        "Why is genetic diversity important in conservation?",
        [
            "It guarantees a species will never go extinct",
            "It helps populations adapt and reduces inbreeding problems",
            "It prevents all mutations",
            "It makes all individuals identical",
        ],
        1,
        "Genetic diversity provides raw material for adaptation and reduces the risks of inbreeding and low fitness in small populations.",
    ),
]


if __name__ == "__main__":
    try:
        run_course(
            {
                "title": "Evolution Interactive Course",
                "subtitle": "An evidence-based introduction to evolutionary biology.",
                "progress_file": "~/.evolution-course-progress.json",
                "modules": MODULES,
                "questions": QUESTIONS,
            }
        )
    except (KeyboardInterrupt, EOFError):
        print("\nSession ended. Progress is saved.")
