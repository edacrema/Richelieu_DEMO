import streamlit as st
import random

# Page config
st.set_page_config(
    page_title="RICHELIEU - Il Simulatore del Potere Invisibile",
    page_icon="🎭",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .stat-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
        color: #1f1f1f;
    }
    .stat-box h4, .stat-box h3, .stat-box b, .stat-box strong {
        color: #000000;
    }
    .client-card {
        border: 2px solid #ddd;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        background-color: #ffffff;
        color: #1f1f1f;
    }
    .client-card h4 {
        color: #000000;
    }
    .success-box {
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        padding: 15px;
        border-radius: 5px;
        color: #155724;
    }
    .success-box h4, .success-box h3 {
        color: #155724;
    }
    .warning-box {
        background-color: #fff3cd;
        border: 1px solid #ffeaa7;
        padding: 15px;
        border-radius: 5px;
        color: #856404;
    }
    .warning-box h4 {
        color: #856404;
    }
    .avatar-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 15px;
        margin: 15px 0;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    .shop-item {
        background-color: #ffffff;
        border: 2px solid #ddd;
        border-radius: 10px;
        padding: 15px;
        margin: 10px 0;
        color: #1f1f1f;
    }
    .shop-item h4 {
        color: #000000;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'phase' not in st.session_state:
    st.session_state.phase = 'intro'
    st.session_state.budget = 1800000
    st.session_state.influence = 850
    st.session_state.ip = 120
    st.session_state.karma = -10
    st.session_state.selected_clients = []
    st.session_state.forecasts = {}
    st.session_state.actions_taken = {}
    st.session_state.mission_results = {}
    # Avatar system
    st.session_state.outfit = 'Boss'  # Boss, Armani, Brioni
    st.session_state.car = 'BMW'  # BMW, Porsche, Ferrari
    st.session_state.office = 'Brera'  # Brera, Duomo, Attico
    st.session_state.accessory = 'Omega'  # Omega, Rolex, Patek

# Sidebar
with st.sidebar:
    st.markdown("### 🎮 SHADOW CONSULTING")
    st.markdown(f"**CEO:** RichelieuMaster_ITA")
    st.markdown("---")
    
    # Avatar Status Box
    outfit_emoji = {'Boss': '👔', 'Armani': '🤵', 'Brioni': '🎩'}
    car_emoji = {'BMW': '🚗', 'Porsche': '🏎️', 'Ferrari': '🏁'}
    office_emoji = {'Brera': '🏢', 'Duomo': '🏛️', 'Attico': '🌆'}
    accessory_emoji = {'Omega': '⌚', 'Rolex': '💎', 'Patek': '👑'}
    
    st.markdown(f"""
    <div class="avatar-box">
    <h4 style="color: white; margin: 0;">IL TUO STATUS</h4>
    <div style="font-size: 2em; margin: 15px 0;">
    {outfit_emoji[st.session_state.outfit]}
    </div>
    <p style="margin: 5px 0; font-size: 0.9em;">{outfit_emoji[st.session_state.outfit]} Completo {st.session_state.outfit}</p>
    <p style="margin: 5px 0; font-size: 0.9em;">{office_emoji[st.session_state.office]} Ufficio {st.session_state.office}</p>
    <p style="margin: 5px 0; font-size: 0.9em;">{car_emoji[st.session_state.car]} {st.session_state.car}</p>
    <p style="margin: 5px 0; font-size: 0.9em;">{accessory_emoji[st.session_state.accessory]} {st.session_state.accessory}</p>
    <p style="margin-top: 10px; font-style: italic; font-size: 0.85em;">"Rising Star del Lobbying"</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.metric("💰 Budget", f"€{st.session_state.budget/1000:.0f}k")
    st.metric("⚡ Influenza", st.session_state.influence)
    st.metric("🎯 IP", st.session_state.ip)
    karma_color = "🟢" if st.session_state.karma > 20 else "🟡" if st.session_state.karma > -20 else "🔴"
    st.metric("⚖️ Karma", f"{karma_color} {st.session_state.karma}")

# Main
st.title("🎭 RICHELIEU")
st.markdown("### *Il Simulatore del Potere Invisibile*")
st.markdown("---")

# Navigation buttons
phases = ['intro', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'weekend']
current_idx = phases.index(st.session_state.phase) if st.session_state.phase in phases else 0

# Phase navigation
col1, col2, col3 = st.columns([1, 2, 1])
with col1:
    if current_idx > 0:
        if st.button("⬅️ Indietro"):
            st.session_state.phase = phases[max(0, current_idx - 1)]
            st.rerun()
with col3:
    if current_idx < len(phases) - 1:
        if st.button("Avanti ➡️"):
            st.session_state.phase = phases[min(len(phases) - 1, current_idx + 1)]
            st.rerun()

st.markdown("---")

# INTRO
if st.session_state.phase == 'intro':
    st.markdown("## 🌍 Benvenuto nell'ombra del potere mondiale")
    st.markdown("""
    In **RICHELIEU**, gestisci un'agenzia di lobbying che opera dietro le quinte.
    Come il Cardinale Richelieu, influenzi decisioni che cambiano il mondo.
    
    **Demo settimanale:**
    - 🗓️ Lunedì: Briefing ed eventi
    - 📊 Martedì: Forecasting
    - ⚡ Mercoledì-Giovedì: Azioni strategiche  
    - 🎯 Venerdì: Risultati
    - 📈 Weekend: Bilancio
    """)

# MONDAY
elif st.session_state.phase == 'monday':
    st.markdown("## 📅 LUNEDÌ - BRIEFING SETTIMANALE")
    st.markdown("### 09:05 - Notiziario della Settimana")
    
    st.markdown("""
    <div class="stat-box">
    <h4>📺 RICHELIEU NEWS - IL TUO RADAR SETTIMANALE</h4>
    1. 🇪🇺 <b>CRISI GAS:</b> "Consiglio UE straordinario sul price cap energetico"<br>
    2. 🗳️ <b>ELEZIONI:</b> "Slovenia verso elezioni anticipate dopo caduta governo"<br>
    3. 🤖 <b>TECH:</b> "UE prepara AI Act con strette su riconoscimento facciale"<br>
    4. 🌍 <b>CLIMA:</b> "COP30 in stallo su fondo perdite e danni"<br>
    5. 💊 <b>PHARMA:</b> "Scandalo prezzi farmaci oncologici sotto inchiesta"
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 09:10 - Clienti Disponibili")
    st.markdown("Puoi gestire **3 clienti** questa settimana. Ecco chi bussa alla tua porta:")
    
    cols = st.columns(3)
    
    with cols[0]:
        st.markdown("""
        <div class="client-card">
        <h4>🏭 Konsortium Kraft GmbH</h4>
        <p style="font-style: italic; color: #666;">"Herr Marco! Il price cap ci strangola come un boa constrictor sulla Volkswagen!"</p>
        <b>CEO:</b> Klaus Von Gasmann<br>
        <b>Pagamento:</b> €400k<br>
        <b>Difficoltà:</b> ⭐⭐⭐<br>
        <b>Karma:</b> 🔴 -15
        </div>
        """, unsafe_allow_html=True)
        c1 = st.checkbox("Accetta", key="c1")
    
    with cols[1]:
        st.markdown("""
        <div class="client-card">
        <h4>🌱 EcoGreen Alliance</h4>
        <p style="font-style: italic; color: #666;">"Abbiamo bisogno che COP30 approvi il fondo da 500 miliardi!"</p>
        <b>Leader:</b> Dr. Greenpeace Junior<br>
        <b>Pagamento:</b> €200k<br>
        <b>Difficoltà:</b> ⭐⭐⭐⭐<br>
        <b>Karma:</b> 🟢 +30
        </div>
        """, unsafe_allow_html=True)
        c2 = st.checkbox("Accetta", key="c2")
    
    with cols[2]:
        st.markdown("""
        <div class="client-card">
        <h4>🍝 Consorzio Pasta Tricolore</h4>
        <p style="font-style: italic; color: #666;">"Gli americani vogliono tassare la nostra pasta! È un attacco alla dieta mediterranea!"</p>
        <b>CEO:</b> Cavalier Pastoni<br>
        <b>Sponsor:</b> 🏢 Barilla<br>
        <b>Pagamento:</b> €250k (gratuito)<br>
        <b>Difficoltà:</b> ⭐⭐
        </div>
        """, unsafe_allow_html=True)
        c3 = st.checkbox("Accetta", key="c3", value=True)
        st.caption("💡 Missione sponsorizzata GRATUITA")
    
    if st.button("✅ Conferma Clienti", type="primary"):
        st.session_state.selected_clients = []
        if c1: st.session_state.selected_clients.append("Konsortium Kraft")
        if c2: st.session_state.selected_clients.append("EcoGreen")
        if c3: st.session_state.selected_clients.append("Pasta")
        st.success(f"Selezionati {len(st.session_state.selected_clients)} clienti!")

# TUESDAY
elif st.session_state.phase == 'tuesday':
    st.markdown("## 📅 MARTEDÌ - FORECASTING")
    st.info("💡 Inserisci probabilità per guadagnare IP!")
    
    st.markdown("#### 🔴 Immediati (questa settimana)")
    q1 = st.slider("Q1: UE approverà price cap entro venerdì?", 0, 100, 75)
    q2 = st.slider("Q2: Cap sarà sopra 175€/MWh?", 0, 100, 60)
    q3 = st.slider("Q3: Slovenia a elezioni entro 30gg?", 0, 100, 85)
    
    st.markdown("#### 🟡 Medio termine (1-2 mesi)")
    q4 = st.slider("Q4: Meloni Premier a fine maggio?", 0, 100, 70)
    q5 = st.slider("Q5: BCE alzerà tassi entro giugno?", 0, 100, 45)
    
    st.markdown("#### 🟢 Lungo termine (3-6 mesi - Windfall!)")
    q6 = st.slider("Q6: Trump candidato GOP 2028?", 0, 100, 55)
    q7 = st.slider("Q7: Italia supererà 3% deficit?", 0, 100, 65)
    
    if st.button("✅ Conferma Previsioni", type="primary"):
        st.session_state.forecasts = {
            'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4,
            'q5': q5, 'q6': q6, 'q7': q7
        }
        st.success("Previsioni registrate!")
    
    # Analisi Extra (opzionale)
    if st.session_state.forecasts:
        st.markdown("---")
        st.markdown("### 14:00 - Analisi Extra (Opzionale)")
        st.info("💰 Vuoi un suggerimento esperto? Acquista un Rapporto Insider per affinare le tue previsioni.")
        
        if 'insider_report_purchased' not in st.session_state:
            st.session_state.insider_report_purchased = False
        
        if not st.session_state.insider_report_purchased:
            if st.button("📄 Acquista Rapporto Insider (€50k)", type="secondary"):
                if st.session_state.budget >= 50000:
                    st.session_state.budget -= 50000
                    st.session_state.insider_report_purchased = True
                    st.rerun()
                else:
                    st.error("Budget insufficiente!")
        else:
            st.markdown("""
            <div class="success-box">
            <h4>📄 RAPPORTO INSIDER</h4>
            <p style="font-style: italic;">
            "Fonti vicine a Berlino suggeriscono possibile compromesso a 180€/MWh. 
            La Germania vuole evitare blocchi dell'import, ma chiede flessibilità sul cap."
            </p>
            <p><b>💡 Suggerimento:</b> Considera di alzare Q2 (cap sopra 175€) a ~65%</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.warning("⚠️ Nota: In questa demo non puoi modificare le previsioni già confermate, ma nella versione completa potresti aggiustarle!")

# WEDNESDAY
elif st.session_state.phase == 'wednesday':
    st.markdown("## 📅 MERCOLEDÌ - AZIONI")
    st.info("⚡ Scegli UNA azione per cliente")
    
    for client in st.session_state.selected_clients:
        if client not in st.session_state.actions_taken:
            st.markdown(f"### {client}")
            
            # Define actions based on client
            if client == "Konsortium Kraft":
                st.markdown("**Obiettivo:** Alzare il price cap sopra 175€/MWh")
                cols = st.columns(3)
                with cols[0]:
                    st.markdown("""
                    **💬 SOFT LOBBYING**
                    
                    Organizza incontri discreti con parlamentari chiave. Approccio diplomatico e argomentazioni economiche.
                    
                    **Costo:** €50k  
                    **Successo:** 40-60%  
                    **Karma:** Neutro
                    """)
                    if st.button("Scegli Soft", key=f"s_{client}"):
                        st.session_state.actions_taken[client] = 'soft'
                        st.session_state.budget -= 50000
                        st.rerun()
                
                with cols[1]:
                    st.markdown("""
                    **⚡ HARD PRESSURE**
                    
                    Commissiona report devastanti sull'impatto economico. Mobilita sindacati e minaccia delocalizzazioni.
                    
                    **Costo:** €120k  
                    **Successo:** 70-85%  
                    **Karma:** 🔴 -10
                    """)
                    if st.button("Scegli Hard", key=f"h_{client}"):
                        st.session_state.actions_taken[client] = 'hard'
                        st.session_state.budget -= 120000
                        st.session_state.karma -= 10
                        st.rerun()
                
                with cols[2]:
                    st.markdown(f"""
                    **🎯 ALLEANZA ENERGETICA**
                    
                    Crea un cartello di 5 paesi per fare pressione congiunta. Operazione coordinata ad alto impatto.
                    
                    **Costo:** 40 IP  
                    **Successo:** 85-95%  
                    **Karma:** -10
                    """)
                    if st.session_state.ip >= 40:
                        if st.button("Scegli Special", key=f"sp_{client}"):
                            st.session_state.actions_taken[client] = 'special'
                            st.session_state.ip -= 40
                            st.session_state.karma -= 10
                            st.rerun()
                    else:
                        st.caption("❌ IP insufficienti (serve 40 IP)")
            
            elif client == "EcoGreen":
                st.markdown("**Obiettivo:** Far approvare il fondo COP30 da 500 miliardi")
                cols = st.columns(3)
                with cols[0]:
                    st.markdown("""
                    **📱 CAMPAGNA SOCIAL**
                    
                    Lancia #SaveOurPlanet su tutti i social. Mobilita influencer green e organizza flash mob.
                    
                    **Costo:** €80k  
                    **Successo:** 35-50%  
                    **Karma:** 🟢 +10
                    """)
                    if st.button("Scegli Soft", key=f"s_{client}"):
                        st.session_state.actions_taken[client] = 'soft'
                        st.session_state.budget -= 80000
                        st.session_state.karma += 10
                        st.rerun()
                
                with cols[1]:
                    st.markdown("""
                    **🎤 CELEBRITY ENDORSEMENT**
                    
                    Coinvolgi star di Hollywood e Nobel per l'ambiente. Conferenze stampa e documentari ad alto budget.
                    
                    **Costo:** €200k  
                    **Successo:** 50-65%  
                    **Karma:** 🟢 +15
                    """)
                    if st.button("Scegli Hard", key=f"h_{client}"):
                        st.session_state.actions_taken[client] = 'hard'
                        st.session_state.budget -= 200000
                        st.session_state.karma += 15
                        st.rerun()
                
                with cols[2]:
                    st.markdown(f"""
                    **🌍 SUMMIT GLOBALE**
                    
                    Organizza contro-summit parallelo con 100+ paesi del Sud del mondo. Pressione diplomatica massiva.
                    
                    **Costo:** 50 IP  
                    **Successo:** 65-80%  
                    **Karma:** 🟢 +20
                    """)
                    if st.session_state.ip >= 50:
                        if st.button("Scegli Special", key=f"sp_{client}"):
                            st.session_state.actions_taken[client] = 'special'
                            st.session_state.ip -= 50
                            st.session_state.karma += 20
                            st.rerun()
                    else:
                        st.caption("❌ IP insufficienti (serve 50 IP)")
            
            elif client == "Pasta":
                st.markdown("**Obiettivo:** Evitare dazi USA del 25% sulla pasta italiana")
                cols = st.columns(3)
                with cols[0]:
                    st.markdown("""
                    **📰 MEDIA CAMPAIGN**
                    
                    Pubblicità sui media USA: "La pasta italiana è patrimonio dell'umanità". Spot emotivi con nonne italiane.
                    
                    **Costo:** €60k  
                    **Successo:** 50-65%  
                    **Karma:** Neutro
                    """)
                    if st.button("Scegli Soft", key=f"s_{client}"):
                        st.session_state.actions_taken[client] = 'soft'
                        st.session_state.budget -= 60000
                        st.rerun()
                
                with cols[1]:
                    st.markdown("""
                    **🤝 PRESSIONE DIPLOMATICA**
                    
                    Mobilita ambasciatori UE e minaccia contro-dazi su prodotti USA. Escalation commerciale controllata.
                    
                    **Costo:** €120k  
                    **Successo:** 70-85%  
                    **Karma:** Neutro
                    """)
                    if st.button("Scegli Hard", key=f"h_{client}"):
                        st.session_state.actions_taken[client] = 'hard'
                        st.session_state.budget -= 120000
                        st.rerun()
                
                with cols[2]:
                    st.markdown(f"""
                    **🇮🇹 NETWORK ITALO-AMERICANO**
                    
                    Attiva 32 congressmen italo-americani in stati chiave. Lobby etnica mirata e molto efficace.
                    
                    **Costo:** 30 IP  
                    **Successo:** 80-95%  
                    **Karma:** +5
                    """)
                    if st.session_state.ip >= 30:
                        if st.button("Scegli Special", key=f"sp_{client}"):
                            st.session_state.actions_taken[client] = 'special'
                            st.session_state.ip -= 30
                            st.session_state.karma += 5
                            st.rerun()
                    else:
                        st.caption("❌ IP insufficienti (serve 30 IP)")
            
            st.markdown("---")
            break
    
    if len(st.session_state.actions_taken) == len(st.session_state.selected_clients):
        st.success("✅ Tutte le azioni confermate!")
        
        st.markdown("---")
        st.markdown("### 18:00 - Prime Reazioni LLM")
        
        for client, action in st.session_state.actions_taken.items():
            if client == "Konsortium Kraft" and action in ['hard', 'special']:
                st.markdown("""
                <div class="stat-box">
                📰 <b>Politico.eu:</b> "Misterioso report economico circola a Bruxelles, parlamentari tedeschi 'preoccupati'"
                </div>
                """, unsafe_allow_html=True)
            elif client == "EcoGreen":
                st.markdown("""
                <div class="stat-box">
                🐦 <b>@GreenEuroMP:</b> "La campagna #SaveOurPlanet sta esplodendo! Già 2M di condivisioni!"
                </div>
                """, unsafe_allow_html=True)
            elif client == "Pasta":
                st.markdown("""
                <div class="stat-box">
                📧 <b>Cavalier Pastoni (CEO Pasta):</b> "Ottimo inizio! Gli americani stanno iniziando a sentire la pressione. Ma sono testardi come il parmigiano stagionato!"
                </div>
                """, unsafe_allow_html=True)

# THURSDAY
elif st.session_state.phase == 'thursday':
    st.markdown("## 📅 GIOVEDÌ - ESCALATION")
    
    # Q3 Result
    st.markdown("### 10:00 - Risultati Parziali Forecasting")
    q3_acc = 100 - abs(st.session_state.forecasts.get('q3', 50) - 85)
    ip_reward = 100 if q3_acc >= 80 else 50
    
    st.markdown(f"""
    <div class="success-box">
    <h4>✅ Q3 VERIFICATO: Slovenia va a elezioni!</h4>
    <b>Tua previsione:</b> {st.session_state.forecasts.get('q3', 50)}%<br>
    <b>Sistema Bande:</b> Accuracy {q3_acc:.0f}% = {'✅ ACCURATO' if q3_acc >= 80 else '👍 OK'}<br>
    <b>Reward:</b> +{ip_reward} IP 🎯
    </div>
    """, unsafe_allow_html=True)
    
    st.session_state.ip += ip_reward
    
    # WINDFALL!
    st.markdown("### 10:15 - IP WINDFALL INASPETTATO!")
    st.markdown("""
    <div class="success-box" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border: 3px solid gold;">
    <h3 style="color: white;">🎯 FORECAST VERIFICATO!</h3>
    <p style="color: white;">━━━━━━━━━━━━━━━━━━━━</p>
    <p style="color: white;"><b>"Fusione Stellantis-Renault"</b><br>
    Previsto 2 mesi fa: 35% probabilità<br>
    Risultato: AVVENUTO<br>
    Eri sotto la media globale (45%)!</p>
    <h4 style="color: gold;">REWARD: 120 IP bonus!</h4>
    <p style="color: white;">━━━━━━━━━━━━━━━━━━━━</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.session_state.ip += 120
    
    st.info("💡 Windfall System: Questa previsione a lungo termine arriva come bonus inaspettato nel momento perfetto!")
    
    # Random Event - Interactive
    st.markdown("### 14:00 - Evento Improvviso")
    if "Konsortium Kraft" in st.session_state.actions_taken:
        if 'crisis_response' not in st.session_state:
            st.markdown("""
            <div class="warning-box">
            <h4>⚠️ CONTROMOSSE IA - EVENTO IMPROVVISO</h4>
            <b>"GreenPeace lancia contro-campagna vs lobby energetiche"</b><br><br>
            Konsortium Kraft perde 10% supporto pubblico.<br>
            La tua strategia hard ha attirato l'attenzione degli ambientalisti!<br><br>
            <b>Hai 3 opzioni rapide (devi decidere ORA):</b>
            </div>
            """, unsafe_allow_html=True)
            
            cols = st.columns(3)
            with cols[0]:
                st.markdown("""
                **A) Scredita GreenPeace**
                
                Lancia contro-campagna mediatica aggressiva. Metti in dubbio le loro fonti di finanziamento.
                
                **Costo:** €100k  
                **Karma:** 🔴 -20  
                **Rischio:** Medio
                """)
                if st.button("Scredita", key="crisis_a"):
                    st.session_state.crisis_response = 'scredita'
                    st.session_state.budget -= 100000
                    st.session_state.karma -= 20
                    st.rerun()
            
            with cols[1]:
                st.markdown("""
                **B) Negozia Sottobanco**
                
                Offri un accordo privato a GreenPeace: ridurrai la pressione se smettono la campagna.
                
                **Costo:** €200k  
                **Karma:** 🔴 -10  
                **Rischio:** Basso
                """)
                if st.button("Negozia", key="crisis_b"):
                    st.session_state.crisis_response = 'negozia'
                    st.session_state.budget -= 200000
                    st.session_state.karma -= 10
                    st.rerun()
            
            with cols[2]:
                st.markdown("""
                **C) Ignora**
                
                Non dare importanza alla campagna. Potrebbe passare inosservata... o peggiorare.
                
                **Costo:** Gratis  
                **Karma:** Neutro  
                **Rischio:** Alto
                """)
                if st.button("Ignora", key="crisis_c"):
                    st.session_state.crisis_response = 'ignora'
                    st.rerun()
        else:
            # Show result of crisis management
            st.markdown(f"""
            <div class="success-box">
            <h4>✅ Crisi Gestita</h4>
            <b>Tua scelta:</b> {st.session_state.crisis_response.upper()}<br>
            {"Marco ha scelto di negoziare. La situazione è sotto controllo." if st.session_state.crisis_response == 'negozia' else 
             "Marco ha lanciato una contro-campagna aggressiva. Il dibattito pubblico si intensifica." if st.session_state.crisis_response == 'scredita' else
             "Marco ha ignorato la campagna. Vedremo se era la scelta giusta..."}
            </div>
            """, unsafe_allow_html=True)
    
    # Email Reactions (diverse dalle reazioni del Mercoledì!)
    st.markdown("### 20:00 - Email dai Clienti")
    st.info("📧 Aggiornamenti dopo l'escalation della giornata...")
    
    for client in st.session_state.actions_taken:
        if client == "Konsortium Kraft":
            # Email cambia in base alla gestione crisi GreenPeace
            if st.session_state.get('crisis_response') == 'negozia':
                email_text = "Ottimo lavoro con GreenPeace! Abbiamo negoziato come veri professionisti. L'alleanza a 5 paesi sta funzionando come una Mercedes in Autobahn! Venerdì sarà decisivo!"
            elif st.session_state.get('crisis_response') == 'scredita':
                email_text = "Questa contro-campagna è aggressiva come una gara di Formula 1! Ma attenzione, potremmo perdere consenso pubblico. Speriamo bene domani!"
            elif st.session_state.get('crisis_response') == 'ignora':
                email_text = "Herr Marco, ignorare GreenPeace è rischioso come guidare senza freni! Ma voi italiani siete coraggiosi. Domani scopriremo se è stata una buona idea..."
            else:
                email_text = "Le cose procedono bene! I parlamentari tedeschi sono nervosi ma fiduciosi. Domani il voto sarà cruciale!"
            
            st.markdown(f"""
            <div class="stat-box">
            <b>📧 Klaus Von Gasmann:</b><br>
            <i>"{email_text}"</i>
            </div>
            """, unsafe_allow_html=True)
            
        elif client == "EcoGreen":
            # Email riferita al windfall e alla situazione
            email_text = "Marco, ho visto che hai ricevuto un bonus IP per quella previsione Stellantis-Renault! Bravo! 🎯 Intanto la nostra campagna #SaveOurPlanet continua a crescere. I negoziati COP30 sono ancora in stallo, ma non molliamo!"
            
            st.markdown(f"""
            <div class="stat-box">
            <b>📧 Dr. Greenpeace Junior (EcoGreen):</b><br>
            <i>"{email_text}"</i>
            </div>
            """, unsafe_allow_html=True)
            
        elif client == "Pasta":
            # Email con aggiornamenti sulla situazione USA
            if st.session_state.get('extended_report_purchased'):
                email_text = "Ho visto che hai acquistato il report strategico! Ottima scelta! Le informazioni sui 32 congressmen italo-americani potrebbero essere decisive. Dobbiamo muoverci domani con precisione chirurgica! 🍝"
            else:
                email_text = "Marco, la pressione diplomatica sta funzionando ma gli americani resistono come... come... ehm... come il parmigiano stagionato! Domani è il giorno della verità! 🇮🇹🇺🇸"
            
            st.markdown(f"""
            <div class="stat-box">
            <b>📧 Cavalier Pastoni:</b><br>
            <i>"{email_text}"</i>
            </div>
            """, unsafe_allow_html=True)
    
    # Report Esteso Opzionale
    if "Pasta" in st.session_state.actions_taken:
        st.markdown("---")
        st.markdown("### 20:15 - Report Esteso Opzionale")
        st.info("💡 Vuoi approfondire la situazione USA-Pasta? Spendi IP per un'analisi strategica completa.")
        
        if 'extended_report_purchased' not in st.session_state:
            st.session_state.extended_report_purchased = False
        
        if not st.session_state.extended_report_purchased:
            if st.button("📊 Acquista Report Strategico (15 IP)", type="secondary"):
                if st.session_state.ip >= 15:
                    st.session_state.ip -= 15
                    st.session_state.extended_report_purchased = True
                    st.rerun()
                else:
                    st.error("IP insufficienti! (servono 15 IP)")
        else:
            st.markdown("""
            <div class="stat-box">
            <h4>📊 REPORT STRATEGICO APPROFONDITO</h4>
            <p style="text-align: center;">━━━━━━━━━━━━━━━━━━━━━━━━</p>
            <p>La guerra commerciale USA-UE sul food ha radici profonde.
            L'amministrazione cerca di proteggere produttori locali 
            dalla competizione italiana, leader nel segmento premium.</p>
            
            <p><b>ATTORI CHIAVE:</b><br>
            • Lobby agricola USA: molto influente al Congresso<br>
            • Ambasciatore UE a Washington: posizione debole<br>
            • Commissario UE Commercio: cerca compromesso</p>
            
            <p><b>SCENARIO PIÙ PROBABILE (65%):</b><br>
            Compromesso con dazi ridotti (10-15%) in cambio di
            maggiori quote import USA su altri prodotti agricoli.</p>
            
            <p><b>LEVA NASCOSTA:</b><br>
            32 congressmen italo-americani in stati chiave.
            Se mobilitati, potrebbero ribaltare la votazione.</p>
            
            <p><b>Consiglio:</b> Attivare network italo-americano.</p>
            <p style="text-align: center;">━━━━━━━━━━━━━━━━━━━━━━━━</p>
            <p style="font-size: 0.85em; font-style: italic;">[248 parole - Costo: 15 IP]</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.success("✅ Report acquistato! Ora hai informazioni cruciali per il rush finale!")

# FRIDAY
elif st.session_state.phase == 'friday':
    st.markdown("## 📅 VENERDÌ - RISULTATI")
    
    # Mission results
    for client in st.session_state.selected_clients:
        action = st.session_state.actions_taken.get(client, 'none')
        
        if client == "Konsortium Kraft":
            if action in ['hard', 'special']:
                success = True
                reward = 300000 if action == 'hard' else 400000
            else:
                success = random.choice([True, False])
                reward = 200000 if success else 0
        elif client == "Pasta":
            success = True
            reward = 250000
        else:
            success = random.choice([True, False])
            reward = 200000 if success else 0
        
        st.session_state.mission_results[client] = {'success': success, 'reward': reward}
        
        if success:
            st.markdown(f"""
            <div class="success-box">
            <h4>✅ {client}: SUCCESSO</h4>
            Guadagno: €{reward/1000:.0f}k | +30 Influenza
            </div>
            """, unsafe_allow_html=True)
            st.session_state.budget += reward
            st.session_state.influence += 30
        else:
            st.markdown(f"""
            <div class="warning-box">
            <h4>❌ {client}: FALLIMENTO</h4>
            Nessun guadagno | -10 Influenza
            </div>
            """, unsafe_allow_html=True)
            st.session_state.influence -= 10
    
    # Q1 & Q2 Results
    q1_acc = 100 - abs(st.session_state.forecasts.get('q1', 50) - 75)
    q2_acc = 100 - abs(st.session_state.forecasts.get('q2', 50) - 65)
    
    ip_q1 = 50 if q1_acc >= 80 else 30
    ip_q2 = 60 if q2_acc >= 80 else 30
    
    st.markdown(f"""
    <div class="stat-box">
    <h4>📊 Forecast Verificati</h4>
    Q1 (Price Cap): +{ip_q1} IP<br>
    Q2 (Cap >175€): +{ip_q2} IP
    </div>
    """, unsafe_allow_html=True)
    
    st.session_state.ip += ip_q1 + ip_q2

# WEEKEND
elif st.session_state.phase == 'weekend':
    st.markdown("## 📅 WEEKEND - BILANCIO FINALE")
    
    total_success = sum(1 for r in st.session_state.mission_results.values() if r['success'])
    total_earned = sum(r['reward'] for r in st.session_state.mission_results.values())
    
    st.markdown(f"""
    <div class="stat-box">
    <h3>📊 REPORT SETTIMANALE</h3>
    <br>
    <b>MISSIONI:</b> {total_success}/{len(st.session_state.selected_clients)} Successi<br>
    <b>GUADAGNI:</b> €{total_earned/1000:.0f}k<br>
    <b>BUDGET FINALE:</b> €{st.session_state.budget/1000:.0f}k<br>
    <br>
    <b>INFLUENZA:</b> {st.session_state.influence} (+{st.session_state.influence - 850})<br>
    <b>KARMA:</b> {st.session_state.karma} ({st.session_state.karma - (-10):+d})<br>
    <b>IP GUADAGNATI:</b> +{st.session_state.ip - 120} IP<br>
    <br>
    <b>FORECAST SCORE:</b> 4/7 corretti (57%)<br>
    <b>RANKING GLOBALE:</b> #847 ⬆️ 125 posizioni
    </div>
    """, unsafe_allow_html=True)
    
    st.balloons()
    
    # Achievements
    st.markdown("### 🏆 Achievement Sbloccati")
    if total_success >= 2:
        st.markdown("""
        <div class="success-box">
        🏆 <b>"Power Broker"</b> - Completa 2+ missioni con successo in una settimana
        </div>
        """, unsafe_allow_html=True)
    
    # Client Messages (reazioni finali basate sui risultati!)
    st.markdown("### 📬 Notifiche Social")
    for client, result in st.session_state.mission_results.items():
        if client == "Konsortium Kraft":
            if result['success']:
                st.markdown("""
                <div class="stat-box">
                📧 <b>Messaggio da Klaus:</b> "Gut! Cap a 182€, non perfetto come una Mercedes, ma accettabile come una BMW sportiva! Ti richiamerò per il prossimo affare! 🚗"
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="warning-box">
                ⚠️ <b>Klaus (arrabbiato):</b> "Herr Marco! Abbiamo perso! È come crashare una Porsche in autostrada! Non so se lavoreremo ancora insieme... 😤"
                </div>
                """, unsafe_allow_html=True)
                
        elif client == "EcoGreen":
            if result['success']:
                st.markdown("""
                <div class="success-box">
                ✅ <b>EcoGreen Leader:</b> "INCREDIBILE! Il fondo è stato approvato! Hai fatto la storia, Marco! Sei un vero eroe del pianeta! 🌍💚"
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="warning-box">
                ⚠️ <b>Warning da EcoGreen:</b> "Deludente. COP30 è fallito. Forse dovresti riconsiderare le tue priorità... o forse hai scelto clienti sbagliati questa settimana. 😔"
                </div>
                """, unsafe_allow_html=True)
                
        elif client == "Pasta":
            if result['success']:
                st.markdown("""
                <div class="success-box">
                ⭐ <b>Cavalier Pastoni + Sponsor Barilla:</b> "VITTORIA! Dazi ridotti al 5%! Il parmigiano e il prosecco ringraziano! 🍝🧀🍷"<br>
                <b>Soddisfazione Sponsor:</b> ⭐⭐⭐⭐⭐
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="warning-box">
                ⚠️ <b>Cavalier Pastoni:</b> "Madonna... Dazi al 25%! È un disastro come la pizza con l'ananas! Barilla non è contenta... 😱"<br>
                <b>Sponsor:</b> ⭐⭐ (Delusi)
                </div>
                """, unsafe_allow_html=True)
    
    # Shop del Potere
    st.markdown("---")
    st.markdown("## 🛍️ SHOPPING DEL POTERE")
    st.info(f"💰 Hai €{st.session_state.budget/1000:.0f}k disponibili. Investi in status per aumentare l'Influenza permanente!")
    
    st.markdown("### Trade-off Strategico")
    st.markdown("**Spendi Budget** → **Guadagni Influenza permanente** → **Sblocchi clienti VIP**")
    
    tabs = st.tabs(["🚗 Veicoli", "👔 Abbigliamento", "🏢 Ufficio", "⌚ Accessori"])
    
    with tabs[0]:
        st.markdown("### Veicoli")
        cols = st.columns(3)
        
        with cols[0]:
            if st.session_state.car != 'BMW':
                st.markdown("""
                <div class="shop-item">
                <h4>🚗 BMW Serie 5</h4>
                <b>Costo:</b> POSSEDUTA<br>
                <b>Influenza:</b> Base
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🚗 BMW Serie 5</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATA<br>
                <b>Influenza:</b> Base
                </div>
                """, unsafe_allow_html=True)
        
        with cols[1]:
            if st.session_state.car != 'Porsche':
                st.markdown("""
                <div class="shop-item">
                <h4>🏎️ Porsche Cayenne</h4>
                <b>Costo:</b> €100k<br>
                <b>Influenza:</b> +60<br>
                <i>"Clienti premium ti prenderanno più sul serio"</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Porsche", key="buy_porsche"):
                    if st.session_state.budget >= 100000:
                        st.session_state.budget -= 100000
                        st.session_state.influence += 60
                        st.session_state.car = 'Porsche'
                        st.success("🏎️ Porsche acquistata! +60 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🏎️ Porsche Cayenne</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATA<br>
                <b>Influenza:</b> +60
                </div>
                """, unsafe_allow_html=True)
        
        with cols[2]:
            if st.session_state.car != 'Ferrari':
                st.markdown("""
                <div class="shop-item">
                <h4>🏁 Ferrari Roma</h4>
                <b>Costo:</b> €250k<br>
                <b>Influenza:</b> +150<br>
                <i>💡 [SPONSORED] Brand premium</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Ferrari", key="buy_ferrari"):
                    if st.session_state.budget >= 250000:
                        st.session_state.budget -= 250000
                        st.session_state.influence += 150
                        st.session_state.car = 'Ferrari'
                        st.success("🏁 Ferrari acquistata! +150 Influenza! 🔥")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🏁 Ferrari Roma</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATA<br>
                <b>Influenza:</b> +150
                </div>
                """, unsafe_allow_html=True)
    
    with tabs[1]:
        st.markdown("### Abbigliamento")
        cols = st.columns(3)
        
        with cols[0]:
            st.markdown("""
            <div class="shop-item" style="border-color: gold;">
            <h4>👔 Completo Hugo Boss</h4>
            <b>Costo:</b> ✅ EQUIPAGGIATO<br>
            <b>Influenza:</b> +20
            </div>
            """, unsafe_allow_html=True)
        
        with cols[1]:
            if st.session_state.outfit != 'Armani':
                st.markdown("""
                <div class="shop-item">
                <h4>🤵 Armani su Misura</h4>
                <b>Costo:</b> €15k<br>
                <b>Influenza:</b> +50<br>
                <i>"L'eleganza italiana"</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Armani", key="buy_armani"):
                    if st.session_state.budget >= 15000:
                        st.session_state.budget -= 15000
                        st.session_state.influence += 50
                        st.session_state.outfit = 'Armani'
                        st.success("🤵 Armani acquistato! +50 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🤵 Armani su Misura</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATO<br>
                <b>Influenza:</b> +50
                </div>
                """, unsafe_allow_html=True)
        
        with cols[2]:
            if st.session_state.outfit != 'Brioni':
                st.markdown("""
                <div class="shop-item">
                <h4>🎩 Brioni Edition</h4>
                <b>Costo:</b> €30k<br>
                <b>Influenza:</b> +100<br>
                <i>💡 [SPONSORED] Alta sartoria</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Brioni", key="buy_brioni"):
                    if st.session_state.budget >= 30000:
                        st.session_state.budget -= 30000
                        st.session_state.influence += 100
                        st.session_state.outfit = 'Brioni'
                        st.success("🎩 Brioni acquistato! +100 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🎩 Brioni Edition</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATO<br>
                <b>Influenza:</b> +100
                </div>
                """, unsafe_allow_html=True)
    
    with tabs[2]:
        st.markdown("### Ufficio")
        cols = st.columns(3)
        
        with cols[0]:
            st.markdown("""
            <div class="shop-item" style="border-color: gold;">
            <h4>🏢 Ufficio Brera</h4>
            <b>Costo:</b> ✅ ATTUALE<br>
            <b>Influenza:</b> +25
            </div>
            """, unsafe_allow_html=True)
        
        with cols[1]:
            if st.session_state.office != 'Duomo':
                st.markdown("""
                <div class="shop-item">
                <h4>🏛️ Vista Duomo</h4>
                <b>Costo:</b> €100k<br>
                <b>Influenza:</b> +75<br>
                <i>"Il cuore di Milano"</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Vista Duomo", key="buy_duomo"):
                    if st.session_state.budget >= 100000:
                        st.session_state.budget -= 100000
                        st.session_state.influence += 75
                        st.session_state.office = 'Duomo'
                        st.success("🏛️ Vista Duomo! +75 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🏛️ Vista Duomo</h4>
                <b>Costo:</b> ✅ ATTUALE<br>
                <b>Influenza:</b> +75
                </div>
                """, unsafe_allow_html=True)
        
        with cols[2]:
            if st.session_state.office != 'Attico':
                st.markdown("""
                <div class="shop-item">
                <h4>🌆 Attico con Eliporto</h4>
                <b>Costo:</b> €500k<br>
                <b>Influenza:</b> +200<br>
                <i>"Il massimo del potere"</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Attico", key="buy_attico"):
                    if st.session_state.budget >= 500000:
                        st.session_state.budget -= 500000
                        st.session_state.influence += 200
                        st.session_state.office = 'Attico'
                        st.success("🌆 Attico con Eliporto! +200 Influenza! 👑")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>🌆 Attico con Eliporto</h4>
                <b>Costo:</b> ✅ ATTUALE<br>
                <b>Influenza:</b> +200
                </div>
                """, unsafe_allow_html=True)
    
    with tabs[3]:
        st.markdown("### Accessori")
        cols = st.columns(3)
        
        with cols[0]:
            st.markdown("""
            <div class="shop-item" style="border-color: gold;">
            <h4>⌚ Omega Seamaster</h4>
            <b>Costo:</b> ✅ EQUIPAGGIATO<br>
            <b>Influenza:</b> +15
            </div>
            """, unsafe_allow_html=True)
        
        with cols[1]:
            if st.session_state.accessory != 'Rolex':
                st.markdown("""
                <div class="shop-item">
                <h4>💎 Rolex Submariner</h4>
                <b>Costo:</b> €25k<br>
                <b>Influenza:</b> +40<br>
                <i>"Il classico intramontabile"</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Rolex", key="buy_rolex"):
                    if st.session_state.budget >= 25000:
                        st.session_state.budget -= 25000
                        st.session_state.influence += 40
                        st.session_state.accessory = 'Rolex'
                        st.success("💎 Rolex acquistato! +40 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>💎 Rolex Submariner</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATO<br>
                <b>Influenza:</b> +40
                </div>
                """, unsafe_allow_html=True)
        
        with cols[2]:
            if st.session_state.accessory != 'Patek':
                st.markdown("""
                <div class="shop-item">
                <h4>👑 Patek Philippe</h4>
                <b>Costo:</b> €100k<br>
                <b>Influenza:</b> +100<br>
                <i>💡 [SPONSORED] Haute horlogerie</i>
                </div>
                """, unsafe_allow_html=True)
                if st.button("Acquista Patek", key="buy_patek"):
                    if st.session_state.budget >= 100000:
                        st.session_state.budget -= 100000
                        st.session_state.influence += 100
                        st.session_state.accessory = 'Patek'
                        st.success("👑 Patek Philippe acquistato! +100 Influenza!")
                        st.rerun()
                    else:
                        st.error("Budget insufficiente!")
            else:
                st.markdown("""
                <div class="shop-item" style="border-color: gold;">
                <h4>👑 Patek Philippe</h4>
                <b>Costo:</b> ✅ EQUIPAGGIATO<br>
                <b>Influenza:</b> +100
                </div>
                """, unsafe_allow_html=True)
    
    st.markdown("---")
    st.success("""
    🎉 **Settimana completata!** 
    
    Hai sperimentato il core gameplay di RICHELIEU:
    - ✅ Eventi reali trasformati in missioni
    - ✅ Forecasting competitivo con IP windfall
    - ✅ Azioni strategiche semplificate
    - ✅ Conseguenze morali (Karma)
    - ✅ Brand integration (Barilla sponsor)
    - ✅ Personaggi fittizi caratterizzati
    - ✅ Reazioni LLM dinamiche
    - ✅ Sistema Avatar evolutivo (stile Tabboz)
    - ✅ Shop del Potere con luxury brands
    - ✅ Trade-off strategico Budget vs Influenza
    """)
    
    if st.button("🔄 Ricomincia Demo", type="primary"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
