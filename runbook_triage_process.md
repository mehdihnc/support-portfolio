# 📚 Internal Runbook: Ticket Triage & SLA

Ce document définit les standards de qualification des tickets entrants et les délais de réponse attendus (SLA) pour l'équipe Support.

## ⏱️ Matrice de Priorités et SLA

| Priorité | Description | Exemples | SLA (Premier Réponse) | SLA (Résolution/W.A) |
|---|---|---|---|---|
| **P1 - Critique** | Service totalement indisponible ou perte de données majeure. | Site down, Paiement impossible, API 500 généralisée. | < 30 min | < 4h |
| **P2 - Majeur** | Fonctionnalité clé dégradée mais contournable. | Export PDF impossible, lenteurs sévères sur le dashboard. | < 2h | < 24h |
| **P3 - Mineur** | Bug cosmétique ou gêne mineure. | Faute de frappe, bouton mal aligné, glitch UI. | < 24h | Next Release |
| **Question / FR** | Demande d'information ou nouvelle fonctionnalité. | "Comment changer mon email ?", "J'aimerais un mode sombre". | < 24h | N/A |

---

## ✅ Checklist de Qualification (Avant Escalade)

Avant d'escalader un ticket aux développeurs (N3), le Support N2 doit valider ces 4 points :

1.  [ ] **Reproduction** : Le problème est-il reproductible ? Avez-vous les "Steps to Reproduce" précis ?
2.  [ ] **Isolation** : Est-ce lié au navigateur, à l'utilisateur ou global ? (Test en navigation privée effectué ?)
3.  [ ] **Logs & Indices** : Avez-vous capturé l'heure précise, le `request_id`, ou une capture de la Console JS / Network ?
4.  [ ] **Scope** : Avez-vous vérifié s'il existe déjà un incident en cours sur [StatusPage] ?

---

## 📨 Modèles de Réponses (Macros)

### 🐛 Réponse : Bug Confirmé (Envoi aux devs)

> Bonjour {{Customer Name}},
>
> Merci pour votre signalement précis.
>
> Je suis parvenu à reproduire le problème de mon côté. Il semble s'agir d'un comportement inattendu lié à la mise à jour récente.
>
> J'ai ouvert un ticket prioritaire (REF-XXXX) auprès de notre équipe technique pour investigation. Je place ce ticket en attente et je reviens vers vous dès que j'ai des nouvelles ou un correctif.
>
> Navré pour la gêne occasionnée.
>
> Cordialement,
> **Mehdi HARCHE-NIF** - Technical Support Engineer

### 💡 Réponse : Demande de Fonctionnalité (Feature Request)

> Bonjour {{Customer Name}},
>
> Merci pour cette suggestion !
>
> Actuellement, la plateforme ne permet pas de faire cela nativement. Cependant, c'est une excellente idée qui pourrait aider d'autres utilisateurs.
>
> J'ai transféré votre demande à notre équipe Produit pour qu'elle soit étudiée lors de la planification des prochaines fonctionnalités. Bien que je ne puisse pas garantir une date de sortie, votre vote a bien été comptabilisé.
>
> N'hésitez pas si vous avez d'autres questions.
>
> Cordialement,
> **Mehdi HARCHE-NIF** - Technical Support Engineer
