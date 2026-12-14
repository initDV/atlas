# Domaine 003 — Recherche et conception du lot 09

**Lot : INFO-081 à INFO-090 — Sécurité applicative.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [OWASP Cheat Sheet Series — application security guidance and threat-aware practices](https://github.com/OWASP/CheatSheetSeries). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [pyca/cryptography — maintained cryptographic software library and API](https://github.com/pyca/cryptography). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-081 — Authentification
- **Fait retenu :** L’authentification établit une identité revendiquée; elle diffère de l’autorisation.
- **Limite :** Le dessin ne prescrit pas de facteurs ni de niveau de confiance universels.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-082 — Autorisation
- **Fait retenu :** L’autorisation vérifie les permissions associées à une action et un objet.
- **Limite :** Les rôles et politiques doivent suivre le contexte et le modèle de risque.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-083 — Stockage de mots de passe
- **Fait retenu :** OWASP recommande une fonction dédiée au stockage de mots de passe avec sel unique.
- **Limite :** Aucun hachage rapide générique ni valeur de coût fixe ne convient universellement.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-084 — Chiffrement symétrique
- **Fait retenu :** Les schémas symétriques authentifiés associent confidentialité et vérification d’intégrité.
- **Limite :** Gestion de clé, nonce et mode doivent être confiés à des bibliothèques documentées.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-085 — Clé publique et privée
- **Fait retenu :** Les schémas asymétriques définissent des relations entre clés publiques et privées pour des opérations particulières.
- **Limite :** Les primitives ne se combinent pas arbitrairement; usage de bibliothèque et protocole documentés requis.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-086 — Signature numérique
- **Fait retenu :** Une signature numérique permet de vérifier l’intégrité et une relation à la clé de signature.
- **Limite :** Elle ne chiffre pas automatiquement le message et ne prouve pas l’identité civile sans infrastructure adaptée.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-087 — Moindre privilège
- **Fait retenu :** Le moindre privilège réduit l’étendue des permissions accordées à un acteur.
- **Limite :** Les besoins et contrôles changent selon tâche, système et menace.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-088 — Bac à sable logiciel
- **Fait retenu :** Une sandbox applique des restrictions d’accès définies par son mécanisme.
- **Limite :** Aucun mécanisme ne garantit une isolation absolue contre toutes les vulnérabilités.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-089 — Paramètres de requête
- **Fait retenu :** OWASP recommande les requêtes préparées paramétrées comme défense principale contre l’injection SQL.
- **Limite :** Le contexte de construction et l’API doivent préserver la séparation des données et du code.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

### INFO-090 — Mise à jour logicielle
- **Fait retenu :** Vérification de signature et provenance peuvent protéger une chaîne de mise à jour lorsqu’elles sont correctement configurées.
- **Limite :** La signature seule n’empêche ni vol de clé ni erreur de déploiement; procédure et politique comptent.
- **Dessin :** scène isométrique originale avec faces et composants distincts; les libellés nomment les éléments et le chemin animé montre le lien fonctionnel.

## Revue et validation du lot

- **Revue visuelle :** INFO-081 à INFO-085 puis INFO-086 à INFO-090, chaque scène examinée individuellement en séries de cinq.
- **Précautions :** aucune configuration de chiffrement ou valeur de coût n’est prescrite comme universelle; l’authentification et l’autorisation sont distinguées; les fiches décrivent leur portée et leurs limites.
- **Validation :** validateur global réussi (300 hologrammes, 3 domaines); audit visuel réussi sur les dix SVG du lot.
- **Blocage restant :** aucun.
