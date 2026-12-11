# État de réalisation — Domaine 1 : processeur

Mis à jour : 2026-12-11

## Autorisation et limite de périmètre

L'utilisateur autorise l'achèvement autonome des 100 hologrammes du domaine 1, par lots de 10 à 15, sans pause de validation entre lots. Le domaine 2 reste expressément hors périmètre.

## Terminé et fusionné avant cette reprise

- Pilote précédent de 16, refait et publié par [PR #6](https://github.com/initDV/atlas/pull/6).
- Notes de statut/résultats du pilote publiées par [PR #7](https://github.com/initDV/atlas/pull/7).
- Les 16 SVG du pilote attendent maintenant une deuxième correction demandée : isométrie seule, trois étiquettes de 16 unités, parallax lent, ombres/lumière cohérente et validateur collision/texte renforcé.

## Travaux de cette nouvelle autorisation

- **Correction du pilote : PR #8 ouverte, non fusionnée.** Les 16 SVG ont été régénérés et examinés individuellement à partir d'aperçus statiques. Validateur, 10 tests et galerie locale passent. Poids : 6 381–20 916 octets, 193 507 octets au total. Chromium n'est pas disponible localement (bibliothèques `libnspr4.so`/`libnss3.so` manquantes), mais tous les contrôles Chromium de la PR sont réussis au viewport mobile et les captures sont conservées dans le [run 48841910465](https://github.com/initDV/atlas/actions/runs/48841910465). Fusion et publication Pages restent à faire.
- **Lot 01 CPU-003 à CPU-012 : recherche terminée avant dessin.** Source et faits appliqués consignés dans [`DOMAIN-1-RESEARCH-BATCH-01.md`](DOMAIN-1-RESEARCH-BATCH-01.md). Aucun des dix dessins de ce lot n'est encore généré.
- **Lots après CPU-012 : non recherchés, non dessinés.** La recherche individuelle préalable reste obligatoire avant chaque lot.
- **Compteur de dessins du domaine :** 16 existants, tous issus du pilote précédent; aucun des 84 nouveaux visuels n'est encore validé/fusionné.
- **Pack de 100 et Release de test :** non créés.

## Journal des lots

| Lot | Sujets | Recherche préalable | Générés | Validateur/tests | Navigateur et revue individuelle | Fusion / Pages |
|---|---|---:|---:|---|---|---|
| Correction pilote | 16 existants | Recherche précédente disponible | 16 régénérés localement | Validateur + 10 tests + génération galerie réussis | Aperçus statiques examinés; contrôles Chromium CI réussis (run 48841910465) | PR #8 ouverte; Pages à confirmer |
| 01 | CPU-003 à CPU-012 | Terminée, rapport local | 0/10 | Non exécutés | Non exécutés | Non fusionné |
| 02+ | À définir dans la liste approuvée | Pas commencé | 0 | Pas exécutés | Pas exécutés | Pas fusionné |

## Reprise

1. Terminer les tests/Chromium du pilote corrigé, vérifier individuellement ses aperçus et publier cette correction par PR.
2. Concevoir les dix dessins CPU-003 à CPU-012 selon la recherche déjà enregistrée; seulement après validation locale publier la prévisualisation et examiner chaque dessin.
3. Pour chaque lot suivant, faire et consigner la recherche avant la génération; garder un journal des dessins refaits et erreurs.
4. Après les 100 dessins, contrôler les 100, créer le pack et l'index, mesurer les octets réels, publier une Release de test et écrire le rapport final.
