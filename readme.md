PROJET MACHINE LEARNING


Contexte
Mettre en place une solution IA, qui permet d’automatiser l’identification des
patients diabétiques en fonction de leurs caractéristiques serait une solution
Innovante dans le domaine de la santé.

Objectifs
On veut mettre en place un modèle d’IA basé sur les modèles de machine
Learning pour identifier a priori la maladie diabétique chez les patients en se
basant sur leurs caractéristiques.
On considère le jeu de données diabetes.csv.

Description des variables :
Le jeu de données contient 768 observations et 9 variables.
La variable cible de ce jeu de données est la variable Outcome (1 si le patient est
diabétique et 0 sinon).

- Pregnancies : Nombre de grossesses du patient (chez les femmes).
  Plus le nombre est élevé, cela peut influencer certains risques médicaux.

- Glucose : Taux de glucose plasmatique (concentration de sucre dans le sang)

- BloodPressure : Pression artérielle diastolique (mm Hg)(Hypertension)

- SkinThickness : Épaisseur du pli cutané tricipital (en mm) ~ Sert à estimer la masse grasse corporelle

- Insulin : Taux d’insuline sérique (μU/ml)(L’insuline est l’hormone qui régule le glucose sanguin)

- BMI(Body Mass Index) : BMI(Indice de masse corporelle) = Poids / taille2 - Surpoids / obésité = facteur majeur de diabète type 2.
Un BMI élevé signifie surpoids ou obésité, facteur de risque du diabète.

- DiabetesPedigreeFunction : Score génétique estimant la probabilité de diabète selon les antécédents familiaux

- Age : Le risque de diabète augmente avec l’âge.

- Outcome : Variable cible
    1 → Patient diabétique

    0 → Patient non diabétique

C’est cette variable que nous voulons prédire.