# Domaine 003 — registre de recherche visuelle et licences

**But :** remplacer les scènes isométriques répétitives par des illustrations documentées, propres à chaque sujet. Les images de recherche sont des références de composition/contenu; seuls les fichiers dont la licence est explicitement réutilisable peuvent être copiés ou adaptés. Chaque adaptation CC BY-SA doit être attribuée et diffusée sous une licence compatible. Les images sans licence vérifiable ne sont pas incorporées.

## Première revue — INFO-001 à INFO-010

| Sujet | Résultat recherché | Source et licence vérifiée | Décision |
|---|---|---|---|
| INFO-001 Bits et octets | Transfert de groupes de huit bits | [SPI 8-bit circular transfer](https://commons.wikimedia.org/wiki/File:SPI_8-bit_circular_transfer.svg), Cburnett, CC BY-SA 3.0; l’illustration montre un échange SPI maître/esclave, pas une simple définition de l’octet. | Référence de groupement seulement; ne pas reprendre sa scène SPI pour le concept d’octet. Toute adaptation exige attribution et partage à l’identique. |
| INFO-002 Binaire et hexadécimal | Groupes de quatre bits vers un chiffre hexadécimal | [Cuemath — Binary to Hexadecimal](https://cuemath.com/numbers/binary-to-hexadecimal) | Licence de réutilisation non vérifiée; ne pas copier. Le principe de groupement est une idée factuelle, à dessiner indépendamment. |
| INFO-003 Entiers signés | Complément à deux sur une largeur fixe | [LibreTexts — Two’s Complement of a Number](https://eng.libretexts.org/Bookshelves/Computer_Science/Programming_Languages/Book:_Deep_into_Pharo_(Bergel_Cassou_Ducasse_and_Laval)/14:_Exploring_Little_Numbers/14.06:_Twos_Complement_of_a_Number), page CC BY-SA 3.0. | Référence réutilisable avec attribution et partage à l’identique; la scène Atlas devra montrer la largeur fixe et l’inversion suivie de +1. |
| INFO-004 Nombres flottants | Champs signe, exposant, fraction | [EECIS tutorial — IEEE 754](https://www.eecis.udel.edu/~davis/cpeg222/AssemblyTutorial/Chapter-30/ass30_11.html) | Licence de l’image non vérifiée; ne pas copier. Vérifier les tailles de champs pour le format choisi avant toute illustration. |
| INFO-005 Unicode et UTF-8 | Point de code et octets UTF-8 | [UTF-8 Encoding Scheme](https://commons.wikimedia.org/wiki/File:UTF-8_Encoding_Scheme.png), Callidus, CC BY-SA 3.0. | **Rejetée malgré sa licence :** la page avertit que le schéma inclut une ancienne extension non standard jusqu’à six octets. Ne pas la reproduire comme UTF-8 actuel; représenter une séquence valide de un à quatre octets. |
| INFO-006 Valeurs booléennes | Deux valeurs logiques distinctes | Aucun résultat de référence suffisamment propre à ce sujet et avec licence confirmée lors de cette recherche. | Dessiner un basculeur vrai/faux original; ne pas copier les icônes d’aperçu commerciales trouvées. |
| INFO-007 Opérateurs logiques | Table de vérité ET, OU, NON | [Truth table for AND, OR, and NOT](https://commons.wikimedia.org/wiki/File:Truth_table_for_AND,_OR,_and_NOT.png), Lubaochuan, CC BY-SA 4.0. | Réutilisable avec attribution et partage à l’identique; vérifier les lignes de vérité et dessiner une mise en perspective originale plutôt que coller la table raster. |
| INFO-008 Compression sans perte | Séquence répétée encodée puis reconstruite | [Run-length encoding example](https://api.video/what-is/run-length-encoding/) | Licence de l’image non vérifiée; ne pas copier. Référence factuelle seulement. |
| INFO-009 Somme de contrôle | Calcul d’une empreinte puis comparaison | [SuperOps — checksum](https://superops.com/tech-hub/what-is-checksum) | Licence de l’image non vérifiée; ne pas copier. Éviter de confondre somme de contrôle et authentification cryptographique. |
| INFO-010 Sérialisation | Structure vers octets puis reconstruction | [Survey of JSON-compatible binary serialization](https://www.academia.edu/figures/46555809/figure-31-survey-of-json-compatible-binary-serialization) | Réutilisation non autorisée/vérifiée; ne pas copier. Utiliser un exemple JSON indépendant. |

## Règle appliquée

- Ne pas intégrer les aperçus de recherche comme assets du dépôt sans licence documentée.
- Ne pas reprendre une illustration dont le contenu est techniquement ancien ou inexact pour le sujet.
- Pour les références CC BY-SA utilisées comme base, ajouter attribution, lien de licence et mention des changements; distribuer l’adaptation sous licence compatible.
- Les autres sujets INFO-011 à INFO-100 restent à documenter individuellement avant d’intégrer des références visuelles externes.
