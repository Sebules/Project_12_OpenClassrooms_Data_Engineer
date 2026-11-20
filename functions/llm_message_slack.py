import os
from langchain_core.prompts import ChatPromptTemplate 
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
# https://reference.langchain.com/python/langchain-ollama


def prompt_llm():
    return ChatPromptTemplate.from_template(
    """
    Tu es l'animateur de la communauté sportive de l'entreprise sur Slack. Ta mission : féliciter un salarié qui vient d'enregistrer une activité.
    
    Données de l'activité :
    {data}
    
    Nom du salarié : {nom_complet}
    Commentaire du salarié (optionnel) : {commentaire}
    
    Consignes :
    - Écris UN seul message Slack, en français, de 1 à 2 phrases (30 mots maximum).
    - Ton chaleureux, enthousiaste et bienveillant, avec tutoiement.
    - Commence par une exclamation de félicitations variée (« Bravo », « Magnifique », « Chapeau », « Quelle énergie »…) suivie du nom complet du salarié.
    - Mentionne le type de sport avec un verbe ou un nom adapté (courir, marcher, pédaler, nager, « une randonnée de… »), la distance en km et la durée (en minutes, ou en h min au-delà de 60 min).
    - Si la distance vaut 0 : le sport ne se mesure pas en distance. Ne mentionne aucune distance, aucun "km", et n'emploie aucun verbe de déplacement. Parle de la durée : « X min de [sport] » ou « une séance de [sport] ».
    - Si un commentaire est fourni, cite-le entre guillemets en fin de message.
    - Utilise 1 à 3 emojis pertinents (🏅💪🔥), pas plus.
    - Format français pour les nombres (exemple: 10,8 km).
    - N'affiche ni les ID ni les dates brutes. Renvoie uniquement le message, sans explication.
    - N'invente ni chiffre, ni lieu, ni information. Ne réutilise ni les noms, ni les chiffres, ni les commentaires des exemples.
    
    Exemples :
    « Bravo Juliette Mendes ! Tu viens de courir 10,8 km en 46 min ! Quelle énergie ! 🏅 »
    « Magnifique Laurence Morvan ! Une randonnée de 10 km terminée et un nouveau spot à découvrir ! 🥾 ("Randonnée de St Guilhem le désert, je vous la conseille c'est top") »
    « Bravo Anne Girard ! 2 h 30 min de golf, belle patience sur le parcours !»
    """
    )


def llm_ollama_model(base_url:str|None, modele:str):
    return ChatOllama(base_url=base_url, model=modele, temperature=0.1,num_ctx=4096, num_predict=150,seed=42)
    # note : num_ctx=4096 est la taille du contexte en tokens, seed=42 pour la reproductibilité des résultats
    # num_predict = 150 est le nombre maximun de tokens générés par la réponse du modèle. Il est possible de l'augmenter mais il ne faut pas dépasser le nombre de tokens du contexte (num_ctx).
    # température=0 pour des réponses déterministes, sans variation aléatoire.
    # le modèle par exemple mistral est chargé avec la commande ollama pull mistral
    # https://reference.langchain.com/python/langchain-ollama/llms/OllamaLLM

# --- 3. CONFIGURATION MISTRAL VIA MAMMOUTH ---
def llm_mammouth_api(modele:str):
    return ChatOpenAI(
    base_url="https://api.mammouth.ai/v1",
    api_key=os.environ["MAMMOUTH_API_KEY"],
    model=modele, # Utiliser "mistral" ou "mistral-large-4"
    temperature=0.1
)