# Domaine 003 — Recherche et conception du lot 09

**Lot : INFO-081 à INFO-090 — Sécurité applicative.** Recherche par sujet avant dessin; les rendus et la revue visuelle sont consignés après le lot.

## Références consultées et portée

- [OWASP Cheat Sheet Series — application security guidance and threat-aware practices](https://github.com/OWASP/CheatSheetSeries). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.
- [pyca/cryptography — maintained cryptographic software library and API](https://github.com/pyca/cryptography). Portée: concepts et implémentations représentés, pas une spécification universelle d’un langage, système ou service.

## Fiches de recherche

### INFO-081 — Authentification
- **Fait retenu :** L’authentification établit une identité revendiquée; elle diffère de l’autorisation.
- **Limite :** Le dessin ne prescrit pas de facteurs ni de niveau de confiance universels.
- **Repère visuel :** `preuve→session` ; exemple de compréhension : «identité déclarée + preuve → session». Ce repère bref est inscrit dans le SVG.

### INFO-082 — Autorisation
- **Fait retenu :** L’autorisation vérifie les permissions associées à une action et un objet.
- **Limite :** Les rôles et politiques doivent suivre le contexte et le modèle de risque.
- **Repère visuel :** `rôle→accès` ; exemple de compréhension : «utilisateur + rôle → autoriser/refuser». Ce repère bref est inscrit dans le SVG.

### INFO-083 — Stockage de mots de passe
- **Fait retenu :** OWASP recommande une fonction dédiée au stockage de mots de passe avec sel unique.
- **Limite :** Aucun hachage rapide générique ni valeur de coût fixe ne convient universellement.
- **Repère visuel :** `sel+KDF` ; exemple de compréhension : «sel + mot de passe → KDF lente → empreinte». Ce repère bref est inscrit dans le SVG.

### INFO-084 — Chiffrement symétrique
- **Fait retenu :** Les schémas symétriques authentifiés associent confidentialité et vérification d’intégrité.
- **Limite :** Gestion de clé, nonce et mode doivent être confiés à des bibliothèques documentées.
- **Repère visuel :** `K→C→K` ; exemple de compréhension : «même clé : chiffrer puis déchiffrer». Ce repère bref est inscrit dans le SVG.

### INFO-085 — Clé publique et privée
- **Fait retenu :** Les schémas asymétriques définissent des relations entre clés publiques et privées pour des opérations particulières.
- **Limite :** Les primitives ne se combinent pas arbitrairement; usage de bibliothèque et protocole documentés requis.
- **Repère visuel :** `pub/priv` ; exemple de compréhension : «clé publique chiffre ; clé privée déchiffre». Ce repère bref est inscrit dans le SVG.

### INFO-086 — Signature numérique
- **Fait retenu :** Une signature numérique permet de vérifier l’intégrité et une relation à la clé de signature.
- **Limite :** Elle ne chiffre pas automatiquement le message et ne prouve pas l’identité civile sans infrastructure adaptée.
- **Repère visuel :** `sign/verify` ; exemple de compréhension : «signer(hash, privée) → vérifier(publique)». Ce repère bref est inscrit dans le SVG.

### INFO-087 — Moindre privilège
- **Fait retenu :** Le moindre privilège réduit l’étendue des permissions accordées à un acteur.
- **Limite :** Les besoins et contrôles changent selon tâche, système et menace.
- **Repère visuel :** `moindre accès` ; exemple de compréhension : «droit requis seulement : lecture de config». Ce repère bref est inscrit dans le SVG.

### INFO-088 — Bac à sable logiciel
- **Fait retenu :** Une sandbox applique des restrictions d’accès définies par son mécanisme.
- **Limite :** Aucun mécanisme ne garantit une isolation absolue contre toutes les vulnérabilités.
- **Repère visuel :** `sandbox` ; exemple de compréhension : «processus confiné ; hôte hors frontière». Ce repère bref est inscrit dans le SVG.

### INFO-089 — Paramètres de requête
- **Fait retenu :** OWASP recommande les requêtes préparées paramétrées comme défense principale contre l’injection SQL.
- **Limite :** Le contexte de construction et l’API doivent préserver la séparation des données et du code.
- **Repère visuel :** `id=?` ; exemple de compréhension : «WHERE id = ? (paramètre, pas concaténation)». Ce repère bref est inscrit dans le SVG.

### INFO-090 — Mise à jour logicielle
- **Fait retenu :** Vérification de signature et provenance peuvent protéger une chaîne de mise à jour lorsqu’elles sont correctement configurées.
- **Limite :** La signature seule n’empêche ni vol de clé ni erreur de déploiement; procédure et politique comptent.
- **Repère visuel :** `verify→install` ; exemple de compréhension : «signature vérifiée → paquet installé». Ce repère bref est inscrit dans le SVG.

## Revue visuelle individuelle et contrôles

Les dix vignettes INFO-081 à INFO-090 ont été réexaminées séparément après le retour signalant un rendu trop générique. Chaque SVG porte maintenant un repère central propre au sujet; l’exemple associé ci-dessus a été vérifié contre son concept. Les vues ont été rendues par Chromium et examinées une par une.

Le lot passe la validation structurelle globale et l’audit du contraste et du relief à 390 px. Les rapports gardent, pour chaque fiche, son fait, sa limite, son repère et son exemple concret.
