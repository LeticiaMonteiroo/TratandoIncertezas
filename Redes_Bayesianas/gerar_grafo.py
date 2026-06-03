import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib.lines import Line2D
import numpy as np

def criar_rede_bayesiana():
    grafo = nx.DiGraph()
    
    grafo.add_edges_from([
        ("ValorAlto", "Fraude"),
        ("LocalIncomum", "Fraude"),
        ("HorarioEstranho", "Fraude"),
        ("DispositivoDesconhecido", "Fraude"),
        ("MuitasTentativas", "Fraude"),
        ("Fraude", "Bloqueio")
    ])
    
    return grafo

def desenhar_rede(grafo, evidencias=None, prob_fraude=None, prob_bloqueio=None):
    
    plt.style.use('seaborn-v0_8-darkgrid')
    fig = plt.figure(figsize=(20, 12), facecolor='#F8F9FA')
    ax = plt.gca()
    ax.set_facecolor('#F8F9FA')
    
    posicoes = {
        "ValorAlto": (-4, 2.5),
        "LocalIncomum": (-4, 1.0),
        "HorarioEstranho": (-4, -0.5),
        "DispositivoDesconhecido": (-4, -2.0),
        "MuitasTentativas": (-4, -3.5),
        "Fraude": (1.5, 0),
        "Bloqueio": (6.5, 0)
    }
    
    node_size_risk = 4000
    for node in ["ValorAlto", "LocalIncomum", "HorarioEstranho", 
                 "DispositivoDesconhecido", "MuitasTentativas"]:
        nx.draw_networkx_nodes(
            grafo, posicoes,
            nodelist=[node],
            node_color='#4A90E2',
            node_size=node_size_risk,
            edgecolors='#2C3E50',
            linewidths=2.5,
            alpha=0.95,
            ax=ax
        )
    
    nx.draw_networkx_nodes(
        grafo, posicoes,
        nodelist=["Fraude"],
        node_color='#FF6B35',
        node_size=5000,
        edgecolors='#2C3E50',
        linewidths=3,
        alpha=0.95,
        ax=ax
    )
    
    nx.draw_networkx_nodes(
        grafo, posicoes,
        nodelist=["Bloqueio"],
        node_color='#27AE60',
        node_size=4600,
        edgecolors='#2C3E50',
        linewidths=2.5,
        alpha=0.95,
        ax=ax
    )
    
    for edge in grafo.edges():
        nx.draw_networkx_edges(
            grafo, posicoes,
            edgelist=[edge],
            arrows=True,
            arrowsize=22,
            arrowstyle='-|>',
            width=2.5,
            edge_color='#555555',
            alpha=0.8,
            min_source_margin=15,
            min_target_margin=15,
            connectionstyle='arc3,rad=0.1',
            ax=ax
        )
    
    labels = {
        "ValorAlto": "Valor Alto",
        "LocalIncomum": "Local Incomum",
        "HorarioEstranho": "Horario Estranho",
        "DispositivoDesconhecido": "Disp. Desconhecido",
        "MuitasTentativas": "Muitas Tentativas",
        "Fraude": "FRAUDE",
        "Bloqueio": "BLOQUEIO"
    }
    
    nx.draw_networkx_labels(
        grafo, posicoes,
        labels,
        font_size=11,
        font_weight="bold",
        font_color='#1a1a1a'
    )
    
    risk_box = FancyBboxPatch(
        (-5.2, -4.5), 2.8, 7.6,
        boxstyle="round,pad=0.02",
        facecolor='#E8F4FD',
        edgecolor='#4A90E2',
        linewidth=2,
        alpha=0.25,
        zorder=0
    )
    ax.add_patch(risk_box)
    
    inference_box = FancyBboxPatch(
        (0, -1.5), 3.2, 2.8,
        boxstyle="round,pad=0.02",
        facecolor='#FFF3E0',
        edgecolor='#FF6B35',
        linewidth=2,
        alpha=0.25,
        zorder=0
    )
    ax.add_patch(inference_box)
    
    decision_box = FancyBboxPatch(
        (5, -1.5), 3.2, 2.8,
        boxstyle="round,pad=0.02",
        facecolor='#E8F8F0',
        edgecolor='#27AE60',
        linewidth=2,
        alpha=0.25,
        zorder=0
    )
    ax.add_patch(decision_box)
    
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', label='Fatores de Risco',
               markerfacecolor='#4A90E2', markersize=10, markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='No de Inferencia',
               markerfacecolor='#FF6B35', markersize=10, markeredgewidth=2),
        Line2D([0], [0], marker='o', color='w', label='Decisao Final',
               markerfacecolor='#27AE60', markersize=10, markeredgewidth=2),
        Line2D([0], [0], color='#555555', lw=2, label='Relacao de Dependencia',
               marker='>', markersize=8)
    ]
    
    legenda = ax.legend(handles=legend_elements, loc='upper right', 
                        fontsize=10, framealpha=0.9, edgecolor='#2C3E50')
    legenda.get_frame().set_facecolor('white')
    for text in legenda.get_texts():
        text.set_color('#1a1a1a')
    
    plt.title(
        "REDE BAYESIANA PARA DETECCAO DE FRAUDES BANCARIAS",
        fontsize=18,
        fontweight="bold",
        color='#1a1a1a',
        pad=25,
        fontfamily='sans-serif'
    )
    
    plt.figtext(
        0.5, 0.96,
        "Modelo probabilistico para analise de risco em transacoes financeiras",
        ha="center",
        fontsize=11,
        style='italic',
        color='#333333'
    )
    
    if evidencias and prob_fraude is not None and prob_bloqueio is not None:
        info_text = "INFORMACOES DA ANALISE\n"
        info_text += "-" * 25 + "\n"
        info_text += "Evidencias Atuais:\n"
        
        evidencia_nomes = {
            "ValorAlto": "Valor Alto",
            "LocalIncomum": "Local Incomum",
            "HorarioEstranho": "Horario Estranho",
            "DispositivoDesconhecido": "Disp. Desconhecido",
            "MuitasTentativas": "Muitas Tentativas"
        }
        
        for var, valor in evidencias.items():
            status = "Sim" if valor == 1 else "Nao"
            info_text += f"  - {evidencia_nomes[var]}: {status}\n"
        
        info_text += "\nResultados:\n"
        info_text += f"  - Fraude: {prob_fraude:.1f}%\n"
        info_text += f"  - Bloqueio: {prob_bloqueio:.1f}%\n"
        
        if prob_fraude >= 70:
            risco = "ALTO"
        elif prob_fraude >= 40:
            risco = "MODERADO"
        else:
            risco = "BAIXO"
        
        info_text += f"\nClassificacao: {risco}"
        
        plt.figtext(
            0.75, 0.12, info_text,
            fontsize=9,
            color='#1a1a1a',
            bbox=dict(boxstyle="round,pad=0.6", facecolor='white', 
                     edgecolor='#2C3E50', alpha=0.95, linewidth=1.5),
            verticalalignment='bottom',
            fontfamily='monospace'
        )
    
    plt.figtext(
        0.5, 0.01,
        "Estrutura probabilistica para estimar ocorrencia de fraude e necessidade de bloqueio | Rede Bayesiana",
        ha="center",
        fontsize=9,
        color='#333333',
        style='italic'
    )
    
    plt.axis("off")
    plt.tight_layout(pad=2.0)
    plt.subplots_adjust(top=0.92, bottom=0.05)
    
    plt.savefig(
        "rede_bayesiana_sofisticada.png",
        dpi=300,
        bbox_inches="tight",
        facecolor='#F8F9FA'
    )
    
    plt.show()

def criar_grafico_barras_resultados(prob_fraude, prob_bloqueio, classificacao):
    
    plt.style.use('seaborn-v0_8-darkgrid')
    fig, ax = plt.subplots(figsize=(10, 6), facecolor='#F8F9FA')
    ax.set_facecolor('#F8F9FA')
    
    categorias = ['Probabilidade de Fraude', 'Probabilidade de Bloqueio']
    valores = [prob_fraude, prob_bloqueio]
    cores = ['#FF6B35', '#27AE60']
    
    bars = ax.bar(categorias, valores, color=cores, alpha=0.85, 
                  edgecolor='#2C3E50', linewidth=2, width=0.6)
    
    for bar, valor in zip(bars, valores):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{valor:.1f}%', ha='center', va='bottom',
                fontsize=14, fontweight='bold', color='#1a1a1a')
    
    ax.axhline(y=70, color='#E74C3C', linestyle='--', linewidth=2, 
               alpha=0.7, label='Alto Risco (70%)')
    ax.axhline(y=40, color='#F39C12', linestyle='--', linewidth=2,
               alpha=0.7, label='Risco Moderado (40%)')
    
    ax.set_ylim(0, 105)
    ax.set_ylabel('Probabilidade (%)', fontsize=12, fontweight='bold', color='#1a1a1a')
    ax.set_title(f'Resultados da Analise de Risco\nClassificacao: {classificacao}',
                fontsize=16, fontweight='bold', color='#1a1a1a', pad=20)
    
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.legend(loc='upper right', fontsize=10)
    
    for label in ax.get_xticklabels():
        label.set_color('#1a1a1a')
        label.set_fontweight('bold')
    
    for label in ax.get_yticklabels():
        label.set_color('#1a1a1a')
    
    plt.tight_layout()
    plt.savefig("resultados_analise.png", dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == "__main__":
    rede = criar_rede_bayesiana()
    
    evidencias_exemplo = {
        "ValorAlto": 1,
        "LocalIncomum": 1,
        "HorarioEstranho": 0,
        "DispositivoDesconhecido": 1,
        "MuitasTentativas": 0
    }
    
    desenhar_rede(rede, evidencias_exemplo, prob_fraude=85.5, prob_bloqueio=76.2)
    
    criar_grafico_barras_resultados(85.5, 76.2, "ALTO")