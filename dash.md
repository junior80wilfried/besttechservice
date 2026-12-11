# DÉVELOPPEMENT DU TABLEAU DE BORD CANDIDAT BESTTECH – INSPIRATION BRIGHTSTEP / HEC

## 1. OBJECTIF

Je souhaite développer une interface de tableau de bord candidat pour BestTech, en prenant comme référence visuelle la capture d'écran fournie de la page Overview de BrightStep / HEC.

L'objectif est de reproduire fidèlement :
- L'organisation générale de l'interface.
- Le design sombre et moderne.
- La navigation horizontale.
- Les cartes de formations.
- Les informations de candidature.
- Le parcours d'inscription.
- Le panneau d'assistance.

Le résultat doit être une interface professionnelle, moderne, intuitive et responsive.

IMPORTANT : il faut adapter cette interface à l'identité BestTech. Ne pas conserver les logos, noms, coordonnées ou textes propres à HEC.

## 2. DIRECTION ARTISTIQUE

Créer un tableau de bord avec une esthétique SaaS premium.

### Palette de couleurs

- Fond principal : #100B19.
- Fond secondaire : #1B1428.
- Cartes : #21192F.
- Violet principal : #9465E8.
- Violet clair : #A77AF5.
- Blanc : #FFFFFF.
- Gris clair : #B9B1C8.
- Vert assistance : #073A2E.
- Cyan : #24DCC1.
- Rouge : #FF7185.

### Typographie

Utiliser Inter ou Manrope.

### Style graphique

- Interface dark mode.
- Coins arrondis.
- Cartes avec fonds légèrement contrastés.
- Ombres discrètes.
- Icônes minimalistes.
- Boutons violets.
- Espacement équilibré.
- Micro-animations.
- Transitions fluides.

Éviter les effets de verre excessifs et les dégradés trop prononcés.

## 3. STRUCTURE DU TABLEAU DE BORD

Créer une interface composée de quatre grandes zones.

### A. BARRE DE NAVIGATION

Créer une navigation horizontale en haut de l'écran.

À gauche :
- Logo BestTech.

Au centre :
- Accueil.
- Candidatures.
- Formations.
- Entretiens.
- Messagerie.

À droite :
- Icône de notifications.
- Avatar de l'utilisateur.
- Menu de profil.

Fonctionnalités :
- Navigation entre les différentes pages.
- Onglet actif visuellement identifiable.
- Menu déroulant du profil.
- Notifications avec compteur.
- Déconnexion.
- Navigation responsive.

### B. SECTION DE BIENVENUE

Afficher un message personnalisé.

Exemple :

« Bienvenue, Junior ! »

Sous le titre :

« Choisissez une formation pour commencer votre candidature. Vous pouvez l'enregistrer et la reprendre à tout moment. »

Ajouter un bouton principal :

« Voir les formations ouvertes »

Le nom du candidat doit provenir de son compte authentifié.

### C. SECTION DES FORMATIONS DISPONIBLES

Afficher les formations sous forme de cartes horizontales, comme sur la capture de référence.

Chaque carte doit contenir :

1. Image de couverture.
2. Catégorie de formation.
3. Titre complet.
4. Date de rentrée.
5. Date limite de candidature.
6. Badge indiquant la proximité de la clôture.
7. Icône calendrier.
8. Bouton circulaire avec flèche.

Exemples de formations BestTech :

- Executive Certificate – Intelligence Artificielle et Data Management.
- Executive Master – Data Science, Analytics et Intelligence Artificielle.
- Executive Certificate – Cybersécurité et Enterprise Security.
- Développement Web et Applications.
- Cloud Computing & DevOps.

Les formations doivent être chargées dynamiquement depuis la base de données.

Ne pas coder les formations directement dans les templates.

#### États des formations

Prévoir les états suivants :

- Inscriptions ouvertes.
- Clôture aujourd'hui.
- Clôture dans trois jours.
- Inscriptions fermées.
- Formation à venir.

Les badges doivent être calculés à partir des dates réelles.

Ajouter un lien :

« Voir toutes les formations »

### D. SECTION INFÉRIEURE

Créer deux panneaux côte à côte.

#### Panneau 1 : COMMENT ÇA SE PASSE ?

Reproduire la présentation en trois étapes numérotées.

Étape 1 :
« Choisissez une formation et sa rentrée. »

Étape 2 :
« Remplissez votre dossier et créez votre espace candidat. »

Étape 3 :
« Suivez chaque étape demandée par BestTech jusqu'à la décision. »

Utiliser des numéros dans des petits carrés violets.

#### Panneau 2 : BESOIN D'AIDE ?

Créer un panneau vert foncé avec :

Titre :
« Besoin d'aide ? »

Description :
« Notre équipe vous accompagne pendant tout le processus de candidature. »

Ajouter trois possibilités :

1. Écrire à l'équipe d'admission.
2. Contacter BestTech sur WhatsApp.
3. Envoyer un email.

Chaque possibilité doit être présentée sous forme de carte interactive avec une icône et une flèche ou un bouton de copie.

Les coordonnées doivent provenir de la configuration réelle de BestTech. Ne pas inventer de numéro de téléphone ou d'adresse email.

## 4. PAGES ET FONCTIONNALITÉS

Développer les pages correspondant à la navigation principale.

### PAGE ACCUEIL

- Message de bienvenue personnalisé.
- Formations ouvertes.
- Dates limites.
- Informations utiles.
- Parcours de candidature.
- Assistance.

### PAGE FORMATIONS

Créer un catalogue des formations disponibles.

Fonctionnalités :
- Recherche.
- Filtrage par catégorie.
- Filtrage par niveau.
- Filtrage par modalité.
- Affichage des dates de rentrée.
- Affichage des dates limites.
- Consultation des détails.

### PAGE CANDIDATURES

Créer un espace personnel permettant au candidat de :

- Consulter ses candidatures.
- Voir les formations choisies.
- Commencer une candidature.
- Enregistrer un brouillon.
- Reprendre une candidature.
- Modifier les informations autorisées.
- Consulter le statut du dossier.
- Consulter les éventuelles demandes de pièces complémentaires.
- Voir la décision finale.

Prévoir les statuts :

- Brouillon.
- Soumise.
- En cours d'examen.
- Documents complémentaires demandés.
- Entretien à planifier.
- Acceptée.
- Refusée.

### PAGE ENTRETIENS

Permettre au candidat de :

- Consulter les entretiens programmés.
- Voir les dates et horaires.
- Consulter les modalités.
- Recevoir les informations de convocation.

Si la prise de rendez-vous est autorisée par l'administration, permettre de sélectionner un créneau disponible.

### PAGE MESSAGERIE

Créer un espace de communication entre le candidat et l'équipe d'admission.

Fonctionnalités :
- Liste des conversations.
- Messages reçus.
- Messages envoyés.
- Consultation des conversations.
- Envoi de messages.
- Indicateur de messages non lus.
- Notifications.

### NOTIFICATIONS

Afficher :
- Confirmation de candidature.
- Changement de statut.
- Demande de documents.
- Convocation à un entretien.
- Réponse de l'administration.
- Rappel de date limite.

## 5. SYSTÈME DE CANDIDATURE

Créer un processus de candidature structuré.

Le candidat doit pouvoir :

1. Sélectionner une formation.
2. Sélectionner une session disponible.
3. Créer ou compléter son profil.
4. Renseigner ses informations personnelles.
5. Ajouter son parcours académique et professionnel.
6. Téléverser les documents demandés.
7. Vérifier son dossier.
8. Soumettre sa candidature.
9. Recevoir une confirmation.
10. Suivre l'évolution de son dossier.

Le formulaire doit être organisé en plusieurs étapes avec un indicateur de progression.

Prévoir la sauvegarde automatique ou explicite du brouillon.

Les documents doivent être stockés de manière sécurisée.

## 6. ESPACE ADMINISTRATEUR

Prévoir une interface administrative permettant de gérer :

- Les candidats.
- Les formations.
- Les sessions.
- Les dates de candidature.
- Les dossiers.
- Les documents.
- Les entretiens.
- Les décisions.
- Les messages.
- Les notifications.

L'administrateur doit pouvoir modifier le statut d'une candidature et communiquer avec le candidat.

Conserver le système d'administration Django existant lorsqu'il est déjà disponible.

## 7. BACKEND ET INTÉGRATION

Le projet BestTech utilise déjà Django.

Conserver cette architecture.

Utiliser :
- Django pour la logique métier.
- Django ORM pour les données.
- Django Authentication pour l'authentification.
- Les templates existants si le projet utilise Django Templates.
- JavaScript pour les interactions.
- CSS pour le design responsive.

Créer les modèles nécessaires uniquement après analyse de la base de données existante.

Prévoir les relations entre :
- Utilisateurs.
- Profils candidats.
- Formations.
- Sessions.
- Candidatures.
- Documents.
- Entretiens.
- Conversations.
- Messages.
- Notifications.

Respecter les permissions et empêcher un candidat d'accéder aux dossiers des autres candidats.

## 8. RESPONSIVE DESIGN

Reproduire la même qualité visuelle sur :

- Desktop.
- Tablette.
- Smartphone.

Sur mobile :
- Navigation transformée en menu adapté.
- Cartes de formations empilées verticalement.
- Panneaux d'assistance adaptés.
- Formulaires faciles à utiliser.
- Textes lisibles.
- Boutons suffisamment grands.

## 9. SÉCURITÉ ET FIABILITÉ

Mettre en place :

- Contrôle d'accès par utilisateur.
- Protection CSRF.
- Validation des formulaires.
- Vérification des fichiers téléversés.
- Contrôle des extensions et tailles de fichiers.
- Protection des informations personnelles.
- Contrôle des autorisations côté serveur.
- Gestion des erreurs.
- Journalisation des actions administratives sensibles.

## 10. MÉTHODE DE DÉVELOPPEMENT

Avant toute modification :

1. Auditer le projet BestTech.
2. Examiner le backend Django.
3. Examiner les modèles et les routes.
4. Identifier les fonctions déjà présentes.
5. Identifier les éventuels modèles de candidature existants.
6. Présenter un plan d'intégration.

Ensuite :

- Créer le design system.
- Construire le layout général.
- Développer le tableau de bord.
- Développer les pages secondaires.
- Connecter les données Django.
- Implémenter les interactions.
- Tester toutes les fonctionnalités.

Ne pas créer de fausses données en production.

Ne pas remplacer inutilement les modèles de données existants.

## 11. RÉSULTAT ATTENDU

Je veux obtenir un portail candidat BestTech reprenant fidèlement l'expérience visuelle de la capture de référence :

- Interface sombre premium.
- Navigation horizontale.
- Accueil personnalisé.
- Cartes de formations avec dates limites.
- Espace de candidature.
- Suivi des dossiers.
- Gestion des entretiens.
- Messagerie.
- Notifications.
- Assistance.

Le résultat doit être un véritable portail fonctionnel connecté à Django, et non une simple maquette statique.

Commence impérativement par l'audit du projet avant de coder.