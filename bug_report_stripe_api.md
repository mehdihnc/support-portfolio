# [INCIDENT-402] Echec critique paiement Stripe (Erreur 500)

**Sévérité :** 🔴 Critique (Bloquant)
**Environnement :** Production
**Impact :** Les clients ne peuvent pas finaliser leurs commandes. Perte de CA estimée.

## Description
Lors de l'étape de paiement, après la saisie des informations bancaires et le clic sur "Valider", l'utilisateur reçoit une erreur visuelle générique. La commande n'est pas créée dans le Back-Office, mais le token Stripe est bien généré côté client.

## Étapes pour reproduire (Steps to Reproduce)
1. Se connecter avec un compte client (`test-user@example.com`).
2. Ajouter l'article "Abonnement Annuel" au panier.
3. Procéder au checkout jusqu'à l'étape paiement.
4. Saisir une carte de test Stripe valide (Visa 4242...).
5. Cliquer sur **Payer**.

**Résultat Attendu :** Redirection vers `/success` et email de confirmation.
**Résultat Actuel :** Loader infini puis message rouge "Une erreur est survenue".

## Investigation Technique (Logs & API)

**1. Analyse Réseau (Chrome DevTools)**
La requête `POST /api/v1/checkout/finalize` retourne un statut **500 Internal Server Error**.

**2. Payload Envoyé (Request)**
```json
{
  "cart_id": 12094,
  "payment_token": "tok_visa",
  "currency": "EUR"
  // MISSING FIELD: "amount" semble absent du payload depuis la mise à jour v2.4
}
