# Résumé – Migration volume Swarm → PVC Kubernetes

**1. Contexte et prérequis**
Migration d'un service PostgreSQL de Docker Swarm (volume local non répliqué) vers un cluster k3s 3 nœuds. Étape critique préalable : stopper le service Swarm avant toute opération (`scale=0`) pour éviter la corruption des données, puis localiser le bon nœud hébergeant le volume avant de faire le `tar`.

**2. Création du PVC avec contrainte de nœud**
Utilisation de la StorageClass `local-path` (provisionnement dynamique, ReadWriteOnce). Un `nodeSelector` sur `worker-01` est obligatoire pour garantir que le pod PostgreSQL monte toujours le même volume local.

**3. Restauration des données via un pod temporaire**
Le PVC restant en `Pending` sans pod actif, un pod `busybox` temporaire est nécessaire pour déclencher la création du PV, y copier l'archive via `kubectl cp`, puis extraire les données. **Point critique :** corriger les permissions avant de supprimer ce pod (`chown -R 999:999`), sous peine d'erreur *"wrong ownership"* au démarrage de PostgreSQL.

**4. Points de vigilance au déploiement**
Vérifier la variable `PGDATA` et le sous-dossier attendu par l'image officielle PostgreSQL (`/var/lib/postgresql/data/pgdata`) pour que la restauration soit au bon niveau. Prévoir une migration vers un `StatefulSet` (utilisé en `Deployment` lors de la migration).

**5. Validation et clôture**
Vérification des bases via `psql` + contrôle des logs. Le cluster Swarm a été maintenu en parallèle **4 jours** avant suppression du volume. Points ouverts : backup automatique non encore en place (ticket INFRA-204) et secrets gérés via `kubectl create secret`.