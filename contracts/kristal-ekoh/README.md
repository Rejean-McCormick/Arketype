# Kristal EkoH

**Lot 02 (2026-12-11) :** le mode explicite `create-ekoh-native` crée une capsule vierge native v9 compacte et non liée. [Contrat, commande et limites](../../docs/23_KRISTAL_EKOH_NATIVE_BLANK_2026-12-11.md). Les espaces historiques restent inchangés.

<!-- ekoh-local-20261210:begin -->
**Complément du 10 décembre 2026 :** [passation FakePlant et frontière d’adoption](../../docs/22_KRISTAL_EKOH_FAKEPLANT_HANDOFF_2026-12-10.md). Le catalogue officiel conserve ses 28 langues ; la projection locale de Konnaxion est désormais limitée aux six langues de travail (de, en, es, fi, fr, it). Aucun changement de schéma candidat, d’admission, ni d’autorisation par instanciation.
<!-- ekoh-local-20261210:end -->

**Extension du 7 décembre 2026 :** le [contrat d’expérience 0.2](EXPERIENCE.md) devient la proposition de conception pour les nouvelles expériences, sans remplacer le format historique 0.1 décrit ci-dessous. Les nouveaux espaces vierges reçoivent les deux schémas candidats et le schéma d’aperçu. Aucun exemple synthétique n’est injecté dans le canon.

Un espace personnel pour conserver et partager ses savoir-faire, leur origine et le niveau auquel on les exerce. Le nom de catalogue est « Kristal EkoH » et son identifiant Arketype est `kristal-ekoh` (PRF-24).

Chaque compétence a sa provenance. Karim peut dire qu’il a appris la mécanique en atelier et la caméra en filmant des matchs du quartier. On peut connaître l’origine d’un savoir-faire avant de disposer d’une évaluation de son niveau. Une attestation ou une observation a un auteur, une date, un contexte et une référence de preuve. Plusieurs évaluations peuvent coexister.

| Niveau candidat | Sens dans le contexte indiqué |
| --- | --- |
| Accompagné | Réalise la tâche avec un appui régulier. |
| Autonome | Réalise seul la tâche dans les conditions décrites. |
| Avancé | Adapte sa pratique quand les conditions changent. |
| Capable de transmettre | Montre, explique et accompagne la pratique. Ce repère décrit une capacité de transmission distincte de la maîtrise technique. |

Cette grille appartient au profil candidat. L’auteur de l’évaluation et sa base restent visibles selon la portée accordée. Le niveau absent s’affiche « non évalué ».

## Référentiels et frontières propriétaires

Le brouillon `profil-savoir-faire` est une variante de conception de ce même profil, et non un second profil actif. Le format candidat `arketype.kristal-ekoh.candidate/0.1` et la grille `kristal-ekoh.proficiency/0.1` sont conservés sans changement de forme. Le repère `can_teach` ne doit pas être interprété comme un niveau ordinal supérieur ni comme un score Smart Vote. Les textes de contexte sont ceux du déclarant ; la langue d’un terme du catalogue ne détermine pas leur langue.

La source de référence retenue est la distribution ESCO 1.2.1 complète en Turtle (28 langues), accompagnée du modèle ESCO 2.0.0 en RDF/XML. Le stockage local appartient à Konnaxion, hors Git (`D:\Konnaxion\10_sources\esco` sur la machine de préparation) ; ce chemin n’est pas un contrat portable du Kristal. Le schéma garde uniquement l’URI officielle et la version de catalogue. Le vocabulaire multilingue appartient au catalogue, sans duplication dans le profil. Wikidata et les rapprochements KQ restent facultatifs.

Le profil est une conception Arketype non normative. L’option `--authoring v11` utilise le Kit embarqué épinglé draft.3, ou le Kit draft.4 explicitement vérifié via `--external-kit` et `--framework`. Elle ne vaut pas admission. La frontière Konnaxion déclarée est encore Kristal `7.0.0-draft.3.1` ; aucun lecteur natif v11 ni mécanisme de publication n’est présumé. Le contrat d’extrait doit être adopté et qualifié indépendamment de la création du workspace.

Ce service utilise la classification ESCO de la Commission européenne. Les rapprochements et projections dérivés ne sont pas la distribution officielle.

## Chaîne à mettre en service

1. **Charger ESCO dans EkoH.** Importer la nomenclature versionnée depuis une distribution officielle conservée localement. Produire un manifeste avec version, empreinte, source et couverture par langue. Indexer les identifiants, libellés, synonymes et relations nécessaires. Conserver les anciennes révisions pour ouvrir les profils déjà publiés et traiter explicitement les concepts retirés. Les niveaux et preuves proviennent du profil personnel.
2. **Rapprocher les concepts avec le Wikidata local.** Construire des candidats à partir des libellés FR/EN, descriptions et types. Garder la trace de l’instantané, du signal et de la décision. Dans le cadre v11, faire allouer les identités locales selon le registre applicable, conserver un lien versionné URI ESCO ↔ KQ (avec espace de noms explicite), puis utiliser le crosswalk Framework KQ ↔ QID. Ce crosswalk connaît les relations exactes, proches, plus larges, plus étroites et associées. Seules les équivalences revues servent à l’expansion exacte de recherche. Préserver les concepts ESCO sans correspondance, les ambiguïtés et les rejets. Le profil et EkoH peuvent fonctionner avec l’URI ESCO pendant ce travail.
3. **Publier un extrait choisi.** Le Kristal personnel garde ses pièces et ses évaluations. Le titulaire autorise un extrait par compétence, destinataire ou portée et finalité. L’extrait de découverte porte une référence à la révision du Kristal, l’identité de compétence, les champs explicitement autorisés, la durée et le statut de l’autorisation. Les références de preuves et l’origine détaillée restent privées par défaut. Un sceau futur pourra vérifier l’émetteur et le contenu exact de l’extrait. Une attestation du niveau relève de son propre émetteur.
4. **Indexer dans EkoH et chercher dans FakePlant.** L’adaptateur devra lier le sujet à une identité reconnue dans le World, vérifier le catalogue et l’autorisation, puis mettre à jour l’index sans doublon. La requête « caméraman » résout une compétence ESCO et cherche les extraits autorisés. Si Karim partage cette compétence avec FakePlant, il apparaît. Une autorisation révoquée ou expirée doit bloquer à la lecture et retirer l’entrée de l’index. Un appel kOA utiliserait un partage distinct pour la ville. Smart Vote conserve sa lecture par domaines CITE-F.

## Périmètre livré

Le schéma et l’exemple sont des modèles candidats. Arketype peut instancier le profil en espace vierge avec son Kit historique ou avec le mode v11 prêt à préparer. L’admission d’un véritable état Kristal et son éventuelle activation suivent les validations du Framework et de l’Authoring Kit. Le miroir Wikidata volumineux, l’import complet ESCO et l’adaptateur d’extraits EkoH ne font pas partie de ces instantanés modifiés. L’exemple FakePlant utilise les deux URI ESCO vérifiées lors du premier correctif. Le niveau caméra et son contexte sont fictifs.
