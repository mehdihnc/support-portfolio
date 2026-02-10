# 📊 SQL Investigation: Blocked Paid Orders (WMS Sync)

**Date** : 10 Février 2026
**Auteur** : Mehdi HARCHE-NIF
**Sujet** : Incohérence entre statut de paiement et statut d'expédition.

## 📌 Contexte & Objectif
Le service client a signalé que plusieurs clients se plaignent de ne pas avoir reçu leur numéro de suivi alors qu'ils ont été débités il y a plus de 48h.
L'objectif est d'identifier toutes les commandes avec le statut `Paid` mais qui n'ont pas encore été transmises au WMS (Warehouse Management System), c'est-à-dire avec un `shipping_status` à `Pending` ou `NULL`.

## 🔍 Requête SQL

J'ai exécuté la requête suivante sur la base de production (replica en lecture) pour isoler les commandes problématiques.

```sql
SELECT 
    o.order_id,
    o.created_at AS order_date,
    c.email AS customer_email,
    o.total_amount,
    o.payment_status,
    o.shipping_status,
    w.wms_sync_error_log
FROM 
    orders o
JOIN 
    customers c ON o.customer_id = c.customer_id
LEFT JOIN 
    wms_logs w ON o.order_id = w.order_id
WHERE 
    o.payment_status = 'Paid' 
    AND (o.shipping_status = 'Pending' OR o.shipping_status IS NULL)
    AND o.created_at >= NOW() - INTERVAL '7 DAYS'
ORDER BY 
    o.created_at ASC;
```

## 💡 Résultats et Analyse

- **Nombre de commandes impactées** : 14
- **Constat** : Toutes les commandes bloquées présentent une erreur dans `wms_sync_error_log` indiquant "Invalid Address Format". Il semble que les adresses contenant des caractères spéciaux ne passent pas la validation du WMS.

## 🚀 Actions Prises
1. **Export CSV** : Liste des 14 commandes envoyée à l'équipe Logistique pour traitement manuel immédiat.
2. **Ticket Bug** : Création du ticket JIRA-402 pour nettoyer/valider les adresses avant l'envoi au WMS.
