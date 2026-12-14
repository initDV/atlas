# Outils

Outils Atlas, écrits avec la bibliothèque standard de Python (aucune dépendance installée) :

- `validate_atlas.py` : métadonnées, dimensions adaptables, viewBox `0 0 480 300` (16:10), marge sûre d'au moins 8 % sur chacun des bords, animations contrôlables, XML, taille, références, IDs et déclencheurs.
- `build_packs.py` : archives ZIP déterministes par domaine et index SHA-256.
- `build_gallery.py` : galerie statique hors ligne avec affichage animé et copies SVG fixes adaptées au 16:10.
- `generate_pilot.py` : génération déterministe des 16 SVG isométriques du pilote, de leurs métadonnées et du manifeste processeur.
- `generate_batch_01.py` : génération déterministe de CPU-003 à CPU-012 après recherche documentée; ajoute leurs dix SVG et métadonnées au manifeste existant.

Exécution : `python3 tooling/validate_atlas.py`, `python3 tooling/build_packs.py` et `python3 tooling/build_gallery.py`. Les deux générateurs écrivent dans `dist/`, ignoré par Git. Aucun pack généré n'est ajouté au dépôt.

Pendant la reprise visuelle approuvée du domaine 1, le validateur strict rejette les CPU restant listés dans `AUDIT_PENDING_ISOMETRIC_IDS` tant qu’ils n’ont pas une scène explicitement marquée et des faces connectées contrôlées. Pour les seuls contrôles de transition (CI et galerie Pages), `--allow-pending-isometric` ignore uniquement l’absence de marqueur de ces identifiants précis; toute géométrie isométrique explicitement marquée mais invalide reste bloquante. Supprimer cette tolérance transitoire une fois les 39 dessins repris.

Les tests automatisés se trouvent dans `tests/`; leurs SVG sont créés temporairement et ne font pas partie de la collection de production.
