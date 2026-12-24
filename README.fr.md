# 🧳 Chatbot d'agence de voyage en arabe (Rasa)

[English version](README.md)

Un chatbot en arabe qui guide l'utilisateur pour réserver un vol ou un hôtel, avec une page web de discussion.

![Recherche d'hôtel dans la page web](docs/screenshot.png)

> **Données de démonstration.** Les vols, hôtels et prix sont des exemples fixes dans `actions/actions.py`. Aucune réservation n'est faite et aucun e-mail n'est envoyé.

## 🎯 Intents Supportés

1. *greet* - Salutations
2. *goodbye* - Au revoir
3. *book_flight* - Réservation de vol
4. *book_hotel* - Réservation d'hôtel
5. *select_option* - Sélection d'option
6. *change_option* - Modification d'option
7. *confirm_reservation* - Confirmation de réservation

## 📦 Installation

Il faut Python 3.8, 3.9 ou 3.10.

```bash
git clone https://github.com/ASSIAbouamir/travel_bot_arabic.git
cd travel_bot_arabic
python3.10 -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -r requirements.txt
rasa train
```

## 🚀 Démarrage

Dans deux terminaux :

```bash
rasa run actions
rasa run --enable-api --cors "*"
```

Ouvrir ensuite `travel_agence_chatbot.html` dans un navigateur, ou lancer `rasa shell`.

## 🎮 Utilisation

### Exemples de commandes

*Réservation de vol :*
- "أريد حجز طيران من الرياض إلى لندن"
- "أريد تذكرة طيران يوم 15 يونيو"
- "أريد السفر الدرجة الأولى"

*Réservation d'hôtel :*
- "أريد حجز فندق في دبي"
- "أريد فندق 5 نجوم لشخصين"
- "أريد فندق في حي المارينا"

*Gestion des réservations :*
- "أختار الخيار الأول"
- "أريد تغيير التاريخ"
- "أؤكد الحجز"

## 🔧 Configuration

### Entités supportées

*Pour les vols :*
- ville_depart : Ville de départ
- ville_destination : Ville de destination
- date_depart : Date de départ
- date_retour : Date de retour
- classe : Classe de voyage
- type_vol : Type de vol (aller-retour/simple)

*Pour les hôtels :*
- ville_hotel : Ville
- quartier : Quartier/Zone
- categorie_hotel : Catégorie d'hôtel
- nombre_personnes : Nombre de personnes

## 🧪 Tests

```bash
rasa data validate
rasa test core --stories tests/test_stories.yml
pip install pytest "packaging<21"
python -m pytest tests/test_actions.py
```

## Limites

- « Changer d'option » répond par un message fixe, sans nouvelle recherche.
- Les dates restent du texte et ne sont pas vérifiées.

## Licence

[MIT](LICENSE)
