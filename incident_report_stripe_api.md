# 🚨 Incident Report: Stripe Payment 500 Error (Checkout)

| Champ | Détails |
|-------|---------|
| **Priorité** | P1 - Critique |
| **Statut** | En cours d'investigation |
| **Composant** | Payment Service / Checkout |
| **Affectés** | Clients Enterprise EU/US |

## 📝 Description
Les utilisateurs rencontrent une erreur bloquante (HTTP 500) lors de la validation du paiement par carte bancaire sur la page de checkout. Le problème semble aléatoire mais récurrent depuis le déploiement de la v2.4.0 ce matin.

## 💥 Impact
- **Perte de revenu directe** : Impossible de finaliser les commandes.
- **Expérience client dégradée** : Abandon de panier et frustration.

## 🌍 Environnement
- **OS/Browser** : Tous (Chrome, Firefox, Safari).
- **Service** : `payment-service` v2.4.0.
- **Date** : 10/02/2026 10:15 CET.

## 🔄 Steps to Reproduce
1. Se connecter avec un compte client.
2. Ajouter un article "SaaS Pro License" au panier.
3. Se rendre sur la page de checkout `/checkout`.
4. Saisir des coordonnées bancaires valides (ou carte de test Stripe).
5. Cliquer sur "Payer".
6. **Résultat** : Une modale d'erreur générique s'affiche "Une erreur est survenue".

## ❌ Résultat Actuel
La requête API `POST /api/v1/payment/process` retourne un code `500 Internal Server Error`.

## ✅ Résultat Attendu
La requête doit retourner `200 OK` et rediriger l'utilisateur vers la page de confirmation de commande.

---

## 🕵️‍♂️ Investigation Technique

### 1. Analyse des Logs Serveur (Node.js)
En filtrant sur Datadog avec le tag `service:payment-api`, je constate une exception non gérée :

```text
Error: Invalid integer: NaN
    at Function.fromObject (/app/node_modules/stripe/lib/utils.js:45:11)
    at PaymentIntent.create (/app/controllers/paymentController.js:89:34)
    at processTicksAndRejections (internal/process/task_queues.js:95:5)
    at async exports.processPayment (/app/routes/payment.js:22:9)
CONTEXT: { "userId": "usr_8823", "cartId": "crt_9901" }
```

### 2. Analyse du Payload (Request Inspection)
J'ai intercepté une requête échouée. Il semble que le champ `amount` soit manquant ou mal formaté dans le corps de la requête envoyée au backend.

**Payload reçu par l'API (KO) :**
```json
{
  "currency": "usd",
  "paymentMethodId": "pm_123456789",
  "customerId": "cus_987654321",
  "metadata": {
    "orderRef": "ORD-2026-001"
  }
  // ⚠️ Le champ "amount" est absent ici
}
```

### 3. Conclusion (Root Cause)
La mise à jour v2.4.0 du frontend ne transmet pas correctement le montant total du panier (`amount`) lorsque le client utilise un code promo spécifique. L'API backend tente de convertir `undefined` en entier pour Stripe, ce qui provoque le crash (NaN).

### 🛠️ Action Plan
1. **Rollback** immédiat du frontend vers v2.3.9 pour rétablir les paiements.
2. Escalade à l'équipe **@Frontend-Team** pour corriger la logique d'envoi du champ `amount`.
3. Création d'un test E2E couvrant le cas "Paiement avec Code Promo".
