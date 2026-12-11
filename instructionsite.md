# MISSION : REFONTE UI/UX ET FONCTIONNELLE DU SITE BESTTECH – INSPIRATION HEC RABAT

## 1. CONTEXTE DU PROJET

Je possède déjà un site web nommé **BestTech**.

Je souhaite réaliser une refonte complète de son interface utilisateur (UI), de son expérience utilisateur (UX), de son organisation visuelle et de ses fonctionnalités afin d'obtenir un site web professionnel comparable, dans sa qualité de conception, à celui de HEC Rabat.

### Site de référence

https://hec.ac.ma/executive-education/certificat/cybersecurity-foundations-et-enterprise-security

La page de référence doit être étudiée attentivement avant toute modification.

L'objectif est de reproduire son approche graphique, son organisation éditoriale, sa navigation, ses composants interactifs et son parcours utilisateur, en adaptant l'ensemble à l'identité et aux activités de BestTech.

**IMPORTANT :** Il ne s'agit pas de copier la marque HEC, son logo, ses textes ou ses images. Il faut reproduire les principes de conception et l'expérience utilisateur en créant une identité propre à BestTech.

---

## 2. RÈGLES ABSOLUES DE CONSERVATION DU PROJET

Le projet BestTech existe déjà.

Tu dois impérativement :

- Analyser intégralement le code source avant de commencer.
- Comprendre l'architecture actuelle du projet.
- Conserver le backend Django existant.
- Conserver la base de données actuelle.
- Conserver les modèles, vues, formulaires et routes existants.
- Conserver les fonctionnalités opérationnelles.
- Conserver les six fiches de formation existantes.
- Conserver les contenus et les images utiles.
- Conserver les fonctionnalités de contact.
- Ne supprimer aucun module sans justification et autorisation.
- Ne pas remplacer le projet par un nouveau template indépendant.
- Ne pas modifier inutilement la structure de la base de données.
- Ne pas casser les URL existantes.

Toute amélioration doit être intégrée progressivement à l'architecture actuelle.

Avant de modifier un fichier, identifier ses dépendances et ses éventuelles répercussions sur les autres fonctionnalités.

Créer une sauvegarde ou une branche Git avant les modifications.

---

## 3. IDENTITÉ VISUELLE DE BESTTECH

Créer une identité graphique professionnelle, moderne et technologique.

### Palette de couleurs

- Bleu nuit : #071B36
- Bleu profond : #0B2D55
- Bleu électrique : #0878E8
- Cyan : #00B8E8
- Blanc : #FFFFFF
- Gris clair : #F4F7FB
- Gris texte : #64748B

### Typographie

Utiliser une combinaison élégante et professionnelle :

- Titres : Manrope ou Inter.
- Paragraphes : Inter.
- Boutons : Inter SemiBold.

### Direction artistique

Le site doit évoquer :

- Une institution de formation professionnelle reconnue.
- Une entreprise spécialisée dans les technologies.
- Un centre d'expertise numérique.
- Une organisation moderne et crédible.

Privilégier :
- Les grandes compositions éditoriales.
- Les espaces blancs généreux.
- Les photographies professionnelles.
- Les sections alternant fonds blancs et fonds bleu nuit.
- Les cartes sobres avec ombres discrètes.
- Les icônes SVG.
- Les animations légères.
- Les transitions fluides.

Éviter les dégradés excessifs, les animations inutiles et les effets visuels qui nuisent à la lisibilité.

---

# 4. STRUCTURE GÉNÉRALE DU SITE

## A. HEADER ET NAVIGATION

Créer un header professionnel inspiré de HEC Rabat.

Il doit contenir :

- Logo BestTech.
- Accueil.
- Expertises.
- Academy.
- Formations.
- À propos.
- Contact.
- Bouton « S'inscrire ».

Fonctionnalités :

1. Header fixe ou sticky lors du défilement.
2. Menus déroulants au survol et au clic.
3. Navigation responsive.
4. Menu hamburger sur mobile.
5. Sous-menus organisés par catégories.
6. Bouton d'inscription toujours facilement accessible.

## B. PAGE D'ACCUEIL

Créer une page d'accueil institutionnelle haut de gamme.

### Hero Section

Reproduire le principe du Hero HEC :

- Grand visuel photographique.
- Logo BestTech.
- Titre principal fort.
- Sous-titre explicatif.
- Bouton « Découvrir nos formations ».
- Bouton « Nous contacter » ou « En savoir plus ».
- Éléments visuels technologiques.

Proposition de texte :

« Développez vos compétences. Maîtrisez les technologies. Construisez votre avenir numérique. »

### Présentation de BestTech

Présenter :
- Qui nous sommes.
- Notre mission.
- Notre vision.
- Nos domaines d'expertise.
- Notre approche pédagogique.

### Domaines d'expertise

Créer des cartes pour :

- Cybersécurité.
- Développement web et logiciel.
- Cloud Computing & DevOps.
- Data Science & Intelligence Artificielle.
- Réseaux et systèmes informatiques.
- Transformation numérique.

Chaque carte doit posséder :
- Une image.
- Un titre.
- Une description.
- Un lien vers la page correspondante.

### Formations à la une

Afficher les formations disponibles sous forme de cartes professionnelles.

Chaque carte contient :
- Image.
- Catégorie.
- Nom de la formation.
- Courte description.
- Durée, si disponible.
- Modalité, si disponible.
- Bouton « Découvrir ».

Les données doivent provenir des formations réellement enregistrées dans BestTech.

### Pourquoi choisir BestTech ?

Créer une section présentant les avantages de l'établissement.

### Témoignages

Prévoir une section de témoignages administrables.

Ne pas inventer de témoignages réels.

### Appel à l'action

Créer une grande section incitant les visiteurs à découvrir les formations ou à contacter BestTech.

---

# 5. PAGE DÉTAILLÉE DE CHAQUE FORMATION

C'est la partie la plus importante de cette refonte.

Chaque formation doit disposer d'une page détaillée inspirée de la page HEC de référence.

La structure doit être cohérente pour les six formations existantes et pour les nouvelles formations futures.

### SECTION 1 : HERO DE LA FORMATION

Afficher :

- Catégorie de la formation.
- Titre complet.
- Description introductive.
- Image principale.
- Bouton « Télécharger la brochure ».
- Bouton « Demander des informations ».
- Bouton « Candidater ».

Sous le Hero, afficher une barre d'informations :

- Durée.
- Nombre de modules.
- Modalité.
- Niveau.
- Prochaine session, si disponible.

Ne jamais inventer ces informations.

### SECTION 2 : PRÉSENTATION DU PROGRAMME

Présenter :
- Description détaillée.
- Objectifs pédagogiques.
- Compétences développées.
- Résultats attendus.

Créer une présentation éditoriale avec une hiérarchie typographique soignée.

### SECTION 3 : PUBLIC CIBLE

Présenter les profils auxquels la formation est destinée.

Exemples :
- Étudiants.
- Professionnels.
- Administrateurs systèmes.
- Développeurs.
- Responsables informatiques.
- Entrepreneurs.

Les profils doivent être adaptés à chaque formation.

### SECTION 4 : PROGRAMME PÉDAGOGIQUE

Créer une section Curriculum.

Afficher les modules dans des cartes ou des accordéons interactifs.

Chaque module contient :
- Numéro du module.
- Titre.
- Description.
- Objectifs.
- Contenu pédagogique.

Ajouter :
- Animation d'ouverture.
- Animation de fermeture.
- Icône de développement.
- Navigation claire.

### SECTION 5 : COMPÉTENCES ET CERTIFICATION

Présenter :
- Compétences acquises.
- Technologies étudiées.
- Outils utilisés.
- Certifications éventuellement préparées.
- Attestation ou certificat délivré, selon les informations disponibles.

### SECTION 6 : CONDITIONS D'ADMISSION

Présenter :

- Niveau académique requis.
- Prérequis techniques.
- Expérience professionnelle éventuelle.
- Documents à fournir.
- Conditions particulières.

### SECTION 7 : PROCESSUS D'INSCRIPTION

Créer un parcours visuel en quatre étapes :

1. Pré-inscription en ligne.
2. Étude du dossier.
3. Entretien ou validation, si applicable.
4. Confirmation et inscription.

Prévoir une navigation vers le formulaire de candidature.

### SECTION 8 : TARIFICATION

Créer une présentation claire des tarifs :

- Frais de dossier.
- Frais d'inscription.
- Frais de formation.
- Modalités de paiement.

Afficher uniquement les tarifs réellement configurés dans la base de données.

Si un tarif n'est pas renseigné, afficher « Nous contacter ».

### SECTION 9 : CONTACT ET CANDIDATURE

Créer une section comprenant :

- Informations de contact.
- Formulaire de demande d'informations.
- Bouton de candidature.
- Coordonnées de BestTech.

---

# 6. FONCTIONNALITÉS INTERACTIVES À DÉVELOPPER

Le site doit aller au-delà d'une simple maquette graphique.

Développer les fonctionnalités suivantes :

### Navigation
- Menus déroulants.
- Header sticky.
- Navigation responsive.
- Ancres de navigation dans les fiches de formation.
- Défilement fluide.

### Formations
- Catalogue dynamique.
- Recherche de formations.
- Filtres par catégorie.
- Consultation des fiches détaillées.
- Téléchargement des brochures.
- Boutons de candidature.

### Formulaires
- Validation côté client et côté serveur.
- Vérification des champs obligatoires.
- Messages de succès et d'erreur.
- Protection contre les soumissions abusives.
- Enregistrement des demandes dans Django.
- Notification à l'administrateur selon la configuration existante.

### Expérience utilisateur
- Accordéons interactifs.
- Cartes avec effets au survol.
- Boutons avec états visuels.
- Animations discrètes.
- Indicateur de progression du défilement si pertinent.
- Retour en haut de page.

### Accessibilité
- Navigation clavier.
- Contrastes suffisants.
- Attributs ARIA.
- Textes alternatifs des images.
- Formulaires accessibles.

---

# 7. ESPACE D'ADMINISTRATION DJANGO

Conserver l'administration existante et l'améliorer si nécessaire.

Prévoir la gestion des éléments suivants :

- Formations.
- Catégories.
- Modules pédagogiques.
- Images.
- Brochures PDF.
- Objectifs pédagogiques.
- Public cible.
- Prérequis.
- Durées.
- Modalités.
- Tarifs.
- Sessions.
- Témoignages.
- Demandes de renseignements.
- Candidatures.

L'administrateur doit pouvoir mettre à jour les informations sans modifier manuellement les fichiers HTML.

Ne pas créer de deuxième système d'administration si le système Django existant permet déjà cette gestion.

---

# 8. RESPONSIVE DESIGN

Le site doit être parfaitement adapté à :

- Ordinateurs de bureau.
- Ordinateurs portables.
- Tablettes.
- Smartphones.

Sur mobile :
- Navigation adaptée.
- Cartes en une colonne.
- Textes lisibles.
- Boutons facilement accessibles.
- Images optimisées.
- Formulaires adaptés.
- Aucun débordement horizontal.

---

# 9. TECHNOLOGIES ET ARCHITECTURE

Conserver prioritairement les technologies déjà présentes dans le projet.

Backend :
- Python.
- Django.
- Base de données existante.

Frontend :
- HTML5.
- CSS3.
- JavaScript.
- Django Templates, si c'est l'architecture actuelle.

Utiliser éventuellement :
- Bootstrap ou Tailwind CSS, uniquement si leur intégration est cohérente.
- Bibliothèque d'icônes SVG.
- Bibliothèque d'animations légère si nécessaire.

Ne pas introduire React, Next.js ou une architecture SPA sans justification technique et sans validation préalable.

Respecter :
- La séparation des responsabilités.
- La réutilisation des composants.
- La sécurité Django.
- La maintenabilité du code.
- Les bonnes pratiques SEO.

---

# 10. SEO ET PERFORMANCE

Mettre en place :

- Balises title et meta description.
- Structure correcte des titres H1, H2 et H3.
- URLs propres.
- Images WebP lorsque pertinent.
- Lazy loading.
- Optimisation CSS et JavaScript.
- Sitemap XML.
- Fichier robots.txt.
- Données structurées adaptées aux formations lorsque les informations sont disponibles.

Optimiser le temps de chargement et les Core Web Vitals.

---

# 11. MÉTHODE DE TRAVAIL OBLIGATOIRE

Ne commence pas par modifier directement tous les fichiers.

Travaille en plusieurs phases.

### PHASE 1 : AUDIT

- Explorer tous les dossiers.
- Examiner les modèles Django.
- Examiner les vues.
- Examiner les routes.
- Examiner les templates.
- Examiner les fichiers CSS et JavaScript.
- Identifier les fonctionnalités existantes.
- Identifier les dépendances.

Produire un rapport d'audit et un plan de modification.

### PHASE 2 : DESIGN SYSTEM

Créer :
- Palette de couleurs.
- Typographie.
- Boutons.
- Cartes.
- Header.
- Footer.
- Composants réutilisables.

### PHASE 3 : REFONTE DE L'ACCUEIL

Réaliser la page d'accueil complète.

### PHASE 4 : REFONTE DES FORMATIONS

Créer un template réutilisable pour les fiches détaillées.

Intégrer les six formations existantes sans perdre leurs données.

### PHASE 5 : REFONTE DES AUTRES PAGES

Améliorer :
- Expertises.
- Academy.
- À propos.
- Contact.

### PHASE 6 : FONCTIONNALITÉS

Implémenter et tester les interactions, formulaires, filtres et fonctionnalités administratives.

### PHASE 7 : TESTS

Vérifier :
- Toutes les routes.
- Tous les formulaires.
- Tous les liens.
- Toutes les images.
- Tous les menus.
- Toutes les fiches de formation.
- L'affichage mobile.
- L'intégration avec Django.
- Les éventuelles régressions.

Corriger les erreurs avant de déclarer le projet terminé.

---

# 12. RÉSULTAT ATTENDU

Je veux obtenir un site BestTech :

- Visuellement haut de gamme.
- Très proche de HEC Rabat dans son approche UI/UX.
- Professionnel et institutionnel.
- Moderne et technologique.
- Responsive.
- Fonctionnel.
- Dynamique.
- Facile à administrer.
- Optimisé pour le référencement.

Le résultat doit être un véritable site web opérationnel et non une simple maquette.

**CONSIGNE FINALE :**

Commence par analyser le projet BestTech existant et présenter le rapport d'audit ainsi que le plan de réalisation.

Ne supprime aucune fonctionnalité existante.

Ne remplace pas les données réelles par des données fictives.

Ne prétends pas qu'une fonctionnalité est opérationnelle si elle n'a pas été testée.

Procède ensuite à la réalisation étape par étape, en privilégiant la qualité visuelle, la cohérence technique et la conservation de l'existant.