# -*- coding: utf-8 -*-
"""
Created on Sun Aug 24 20:01:42 2025

@author: younn
"""

import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox;
import os
import json

# Création de la fenêtre principale
root = tk.Tk()
root.title("Quiz")  # Titre de la fenêtre
root.geometry("500x400")  # Dimensions
root.configure(bg="#f0f0f0")  # Couleur de fond

#Fonctions
#Afficher le quiz dans une nouvelle fenêtre
def start_quiz():
    reponse = tk.StringVar()
    filename = "questions.json"
    if not os.path.isfile(filename):
        messagebox.showinfo("Information", "Aucun quiz existant.")
        return

    # Charger les questions depuis le JSON
    try:
        with open(filename, "r", encoding="utf-8") as file:
            questions = json.load(file)
    except:
        messagebox.showerror("Erreur", "Impossible de lire le fichier JSON.")
        return

    if not questions:
        messagebox.showinfo("Information", "Le quiz n'a aucune question.")
        return

    # --- Fenêtre dédiée ---
    fenetre_quiz = tk.Toplevel()
    fenetre_quiz.title("Quiz culture")
    fenetre_quiz.geometry("500x300")

    # Variables d'état
    index = tk.IntVar(value=0)
    score = tk.IntVar(value=0)
    reponse = tk.StringVar()

    # Widgets
    label_question = tk.Label(fenetre_quiz, text="", wraplength=400, font=("Arial", 12))
    label_question.pack(pady=10)

    frame_options = tk.Frame(fenetre_quiz)
    frame_options.pack()

    label_progress = tk.Label(fenetre_quiz, text="")
    label_progress.pack(pady=5)

    def afficher_question():
        """Met à jour l'affichage avec la question courante"""
        i = index.get()
        if i >= len(questions):
            messagebox.showinfo("Résultat", f"Score final : {score.get()} / {len(questions)}")
            fenetre_quiz.destroy()
            return
    
        q = questions[i]
        label_question.config(text=q["question"])
        label_progress.config(text=f"Question {i+1} sur {len(questions)}")
    
        # Nettoyer les anciennes options
        for widget in frame_options.winfo_children():
            widget.destroy()
    
        # Coche la première réponse par défaut
        reponse.set(q["options"][0])
    
        # Créer les boutons radio
        for opt in q["options"]:
            tk.Radiobutton(frame_options, text=opt, variable=reponse, value=opt).pack(anchor="w")
    
    
    def suivant():
        """Valide la réponse et passe à la question suivante"""
        i = index.get()
    
        # Vérifier que l'utilisateur a bien sélectionné une réponse
        if not reponse.get():
            messagebox.showwarning("Attention", "Choisis une réponse avant de continuer.")
            return  # Ne pas avancer tant qu'il n'y a pas de choix
    
        # Vérifier la réponse
        if reponse.get() == questions[i]["answer"]:
            score.set(score.get() + 1)
    
        # Passer à la question suivante
        index.set(i + 1)
        afficher_question()

    bouton_suivant = tk.Button(fenetre_quiz, text="Suivant", command=suivant)
    bouton_suivant.pack(pady=10)

    afficher_question()  # afficher la première question
    
    
#Titre de l'app
titreapp = Label(root , text = "Quiz culture",height=5)
titreapp.pack()

#Boutons
addBtn = tk.Button(root,text = "Commencer le quizz",command=start_quiz)
addBtn.pack(pady=5)

# Lancement de l'interface
root.mainloop()