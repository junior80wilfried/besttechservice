# Rapport d'audit — Refondation du site BestTech

## Etat initial

- Projet Django conserve dans `besttech_backend/`.
- Pages publiques actuelles servies comme fichiers statiques depuis `besttech_backend/static/site/`.
- Accueil Django conserve une redirection vers `/static/site/index.html`.
- Routes API actuelles :
  - `/api/contact/`
  - `/api/health/`
- Administration Django active pour les demandes de contact.
- Base de donnees SQLite active : `besttech_backend/db.sqlite3`.
- Deux demandes de contact existantes au moment de l'audit.
- Treize tests du module `contact` passes.
- Controle Django `manage.py check` sans erreur.

## Architecture constatee

- Backend : Django, avec le modele `ContactRequest`, le formulaire `ContactForm`, les vues API et l'administration CSV.
- Frontend : HTML, CSS et JavaScript statiques, avec plusieurs feuilles de style partagees.
- Nombre de pages HTML publiques : 15.
- Formations detaillees presentes :
  - CCNA
  - CCNP Enterprise
  - DevNet Associate
  - CCNA Security
  - CyberOps Associate
  - Cisco Ethical Hacker
  - Cybersecurity Foundations & Enterprise Security
- Le catalogue contient sept fiches, dont une formation Cybersecurity Foundations.

## Elements deja operationnels

- Menu responsive.
- Sous-menus desktop.
- Catalogue avec recherche et filtres.
- Accordions sur les fiches de formation.
- Formulaire de contact client/server.
- Validation des champs obligatoires.
- Champ honeypot anti-spam.
- Limitation du taux de soumission.
- Controle d'origine CORS.
- Sauvegarde des demandes dans Django.
- Notification administrateur et autoreponse selon la configuration e-mail.
- Export CSV des demandes depuis l'administration.
- Menu cookies avec preferences locales.
- Bouton WhatsApp.

## Points d'attention

- Le projet n'est pas actuellement dans un depot Git ; aucune sauvegarde versionnee n'est disponible.
- La redirection actuelle et les pages statiques doublent les mecanismes de navigation.
- Certaines informations publiques utilisent des valeurs placeholders ou sont a confirmer :
  - nombre d'annees d'experience ;
  - nombre de projets ;
  - temoignage client ;
  - certifications exactes de l'equipe ;
  - dates de sessions ;
  - volume horaire ;
  - frais d'examen ;
  - inclusion des supports et ateliers.
- Le fichier de reference HEC fourni retourne une erreur 404 au moment de l'audit.
- Les pages HTML dupliquent une grande partie du header, du footer et des scripts.
- L'administration ne gere pas encore les formations, modules, tarifs, sessions ou temoignages comme objets de base de donnees.
- Les titres et meta descriptions sont partiellement incoherents d'une page a l'autre.
- Aucun sitemap XML ni fichier robots.txt n'est actuellement present.
- Les pages doivent etre verifiees pour les liens, alt text, debordements mobiles et contrastes.

## Plan de realisation

1. Sauvegarder le projet avant toute modification.
2. Introduire un design system sans casser les classes et pages existantes.
3. Refaire progressivement la page d'accueil.
4. Transformer les fiches HTML en composants reutilisables uniquement si cette modification reste compatible avec l'architecture Django.
5. Ameliorer les pages Expertises, Academy, Methode, Blog, Evenements et Contact.
6. Ajouter les interactions manquantes avec tests.
7. Generaliser les donnees administrables pour les formations seulement apres validation du modele cible.
8. Executer les tests Django, les verifications d'integrite, puis les tests responsive.

## Règle d'implementation

- Conserver les URL existantes.
- Conserver les six parcours d'origine ainsi que la septieme formation Cybersecurity Foundations.
- Conserver la base SQLite existante.
- Ne pas remplacer les contenus reels par des données fictives.
- Ajouter les placeholders uniquement dans le rapport ou avec un marquage explicite, jamais comme information vraie.

## Etat de la phase 2

- Palette BestTech centralisee dans `static/site/page.css`.
- Couleurs principales ajoutees : bleu nuit, bleu profond, bleu electrique, cyan, blanc et gris.
- Polices Inter et Manrope chargees comme systeme typographique partage.
- Rayons, ombres et transitions harmonises.
- Boutons principaux normalises avec état survole.
- Cartes de formations, expertises, articles, evenements et fiches detaillees connectees au même systeme visuel.
- Les treize tests Django passent apres les modifications CSS.

## Etat de la phase 3

- Hero de l'accueil reformule autour des compétences, des technologies et des formations.
- Ancien tableau de preuves fictives remplacé par les domaines d'expertise réellement proposés.
- Section de présentation BestTech ajoutée.
- Six domaines d'expertise présentés avec liens vers les pages existantes.
- Trois formations mises à la une : CCNA, DevNet Associate et CyberOps Associate.
- Appel à l'action vers le catalogue et le formulaire de contact.
- Témoignage fictif et statistiques non vérifiées supprimés de l'accueil.
- Le bouton d'inscription pointe vers le formulaire de formation.

## Etat de la phase 4

- Les sept fiches de formation utilisent les feuilles communes `page.css` et `formations.css`.
- Les sommaires bénéficient d'un état actif calculé au défilement.
- Les accordions utilisent une icône commune d'ouverture et de fermeture.
- Les cartes d'information, la barre latérale et les grilles utilisent les mêmes rayons et ombres.
- Chaque fiche dupliquée conserve son URL, son contenu et son lien de candidature.
- Les boutons d'inscription du header sont reliés au bon cours dans le formulaire de contact.
- Le typographie des fiches est alignée sur Inter et Manrope.
- Aucun fichier de brochure n'est inventé : les boutons de téléchargement ne sont ajoutés que lorsqu'une brochure réelle existe.

## Etat de la phase 5

- Academy présente un titre institutionnel plus direct et un bouton d'inscription vers le formulaire.
- Expertises utilise une préface unifiée pour les cinq services existants.
- Méthode conserve les cinq étapes réelles tout en améliorant le titre et les cartes.
- Contact reformule l'introduction pour privilégier un échange concret sans promesse non vérifiée.
- Le bouton principal du formulaire est intitulé « Envoyer ma demande ».
- Le catalogue et les pages Blog/Evenements utilisent Inter et Manrope.
- Les styles des introductions, cartes de méthode et appels à l'action sont centralisés dans `page.css`.

## Etat de la phase 6

- Menus mobiles fermables par la touche Escape.
- Sous-menus conservant leurs états ARIA.
- Lien « Aller au contenu » ajoute pour la navigation clavier.
- Bouton « retour en haut » ajoute avec gestion du mouvement reduit.
- Compteur live du catalogue ajoute.
- Filtres du catalogue associes a l'etat `aria-pressed`.
- Formulaire de contact associe a l'etat `aria-busy` pendant l'envoi.
- Quinzieme test statique ajoute pour verifier les pages publiques principales.
