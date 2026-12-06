# Kristal EkoH — qualification du lot 01 (2026-12-06)

**Statut :** profil métier candidat, enregistré ; qualification ciblée locale, pas de qualification de release.

## Références

- Arketype `6756b8f`, poussé sur `main` (sortie GitSink communiquée par le propriétaire).
- Konnaxion `7bc3b95`, poussé sur `main` ; prévol des sources ESCO uniquement.
- [Contrat candidat](../contracts/kristal-ekoh/README.md) et [schéma](../contracts/kristal-ekoh/portfolio.schema.json).
- Framework 11.0.0-draft.4 et Kit externe 4.0.0-draft.4 utilisés pour la préparation ciblée du pack ; le Kit v11 embarqué reste épinglé draft.3 et les 19 modèles historiques gardent Kit 3.2.4. La frontière native Konnaxion reste v7.

## Preuves Windows communiquées par le propriétaire

| Contrôle | Résultat |
|---|---|
| `git diff --check` | 0 |
| `python -m unittest discover -s tests -p test_kristal_ekoh.py -v` | 1/1, OK, 0.743 s |
| `python arketype.py profiles` | Code 0, PRF-24 `kristal-ekoh` → `dossier-suivi` |
| GitSink | commit `6756b8f`, push réussi |

Les contrôles sont rapportés à partir de la console du propriétaire ; ils n'ont pas été rejoués pour cet overlay documentaire. Ils vérifient l'espace vierge et l'enregistrement, pas les assertions d'une personne ni la conformité d'un état admis.

## Preuves et limites du pack initial

Le rapport `LIRE-MOI.md` du pack lot 01 documentait une suite Arketype sur capture : 94 tests, 84 succès, 4 sauts, 3 erreurs et 3 échecs, les mêmes six problèmes qu'avant le patch (actifs visuels et reçus historiques absents des captures). Il rapportait aussi la validation du schéma candidat, quatre tests ciblés du Kit externe et une instanciation PRF-24 distincte. Ces résultats ne prouvent pas une release complète ni l'état des actifs du checkout Windows.

L'exemple FakePlant reste synthétique : les deux URI ESCO ont fait l'objet d'une vérification ciblée dans la distribution 1.2.1, pas les compétences de la personne. Le profil n'accorde aucun droit de partage. L'admission native, les preuves, la révocation, la recherche de personnes et la publication du Wiki distant restent à qualifier. Le catalogue imprimable historique n'a pas été régénéré. Aucun verrou ni numéro de release n'est modifié.
