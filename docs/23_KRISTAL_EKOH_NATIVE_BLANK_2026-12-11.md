# PRF-24 — Kristal EkoH vierge natif (lot 02, 2026-12-11)

Le profil unique PRF-24 reste enregistré comme dossier-suivi. Le nouveau mode
explicite crée un **dossier natif v9 compact**, distinct de l'ancien espace
de travail vierge (qui reste disponible et inchangé). Le Framework 11.0.0-draft.4
et le Kit externe 4.0.0-draft.4 sont vérifiés par empreinte. Aucun changement
aux 19 modèles historiques, au Kit embarqué, aux schémas candidats 0.1/0.2,
au multilingue, ou au catalogue ESCO.

```powershell
python arketype.py create-ekoh-native --slug kristal-ekoh-vierge-natif --title "Kristal EkoH" --parent "C:\mycode\Konnaxion\Tandem_Local" --external-kit "C:\mycode\Kristal\Kristal-Authoring-Kit" --framework "C:\mycode\Kristal\Kristal-Framework"
```

Le mode --dry-run ne crée rien. Python avec jsonschema et Node.js sont requis.
Le Kit crée un workspace temporaire, enregistre le contrat logique
`konnaxion.ekoh.native-dossier/1.0` (lot 01), vérifie puis construit les deux
documents natifs. Le Framework JS vérifie indépendamment les deux engagements.
Seuls trois fichiers sont conservés : logical-artifact.json, state-snapshot.json
et arketype.native-instance.json (métadonnées descriptives de création). Ni outils,
ni catalogue, ni fichiers d'exemples copiés. Il s'agit d'une capsule logique,
pas d'un workspace d'édition autonome. Le candidat 0.2 est inclus dans le payload
de l'artefact ; sa liste d'expériences est vide. L'empreinte source suit exactement
le JSON UTF-8 compact trié utilisé par le lot 01.

Le sujet `urn:kristal:unbound:<slug>` est un marqueur réservé non lié et ne
désigne **aucun titulaire**. La capsule vierge ne représente pas une personne
fictive (synthetic=false), ni une identité réelle. Le host EkoH doit explicitement
refuser tout sujet unbound, puis contrôler la liaison authentifiée et la création
d'une nouvelle révision lorsque le propriétaire initialise son dossier.
Aucune admission, publication, activation v11, consentement ou score n'est créé.
Le lecteur synthétique du lot 01 reste réservé au scénario FakePlant. L'admission
réelle, l'édition et l'interface Mon EkoH restent le chantier suivant, sous
contrôle du propriétaire Konnaxion. Aucun KQ/KP/KA/KS inventé.

Tests : test_kristal_ekoh_native.py avec EKOH_EXTERNAL_KIT et EKOH_FRAMEWORK,
plus tests historique et expérience PRF-24. Le pack local vérifie aussi la cohorte
native de 40 personnes (164 expériences), sans modifier les dossiers sources.
