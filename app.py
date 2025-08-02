# memento_mori/app.py

from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime, timedelta

app = Flask(__name__)


def converter_horas_para_tempo(total_horas):
    if total_horas < 0: total_horas = 0
    total_minutos = total_horas * 60
    anos = int(total_minutos // (365.25 * 24 * 60))
    minutos_restantes = total_minutos % (365.25 * 24 * 60)
    meses = int(minutos_restantes // (30.44 * 24 * 60))
    minutos_restantes %= (30.44 * 24 * 60)
    dias = int(minutos_restantes // (24 * 60))
    minutos_restantes %= (24 * 60)
    horas = int(minutos_restantes // 60)
    minutos = int(minutos_restantes % 60)
    return f"{anos} anos, {meses} meses, {dias} dias, {horas} horas e {minutos} minutos"


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/calcular', methods=['POST'])
def calcular():
    try:
        data_nascimento_str = request.form['dob']
        data_nascimento = datetime.strptime(data_nascimento_str, '%Y-%m-%d')
        h_sono_dia = float(request.form.get('tempo_sono', 0))
        h_desperdicado_dia = float(request.form.get('tempo_desperdicado', 0))
        h_estudo_dia = float(request.form.get('tempo_estudo', 0))
        h_treino_dia = float(request.form.get('tempo_treino', 0))
        h_familia_dia = float(request.form.get('tempo_familia', 0))
        h_trabalho_dia = float(request.form.get('tempo_trabalho', 0))
        dias_estudo_semana = int(request.form.get('dias_estudo', 0))
        dias_treino_semana = int(request.form.get('dias_treino', 0))
        dias_familia_semana = int(request.form.get('dias_familia', 0))
        dias_trabalho_semana = int(request.form.get('dias_trabalho', 0))
    except (ValueError, TypeError):
        return redirect(url_for('index'))

    hoje = datetime.now()
    expectativa_vida_anos = 75
    data_morte_estimada = data_nascimento + timedelta(days=expectativa_vida_anos * 365.25)

    if hoje > data_morte_estimada:
        tempo_restante_delta, idade_delta = timedelta(0), data_morte_estimada - data_nascimento
    else:
        tempo_restante_delta, idade_delta = data_morte_estimada - hoje, hoje - data_nascimento

    dias_vividos = idade_delta.days
    semanas_vividas = dias_vividos // 7
    total_semanas_vida_teorica = expectativa_vida_anos * 52
    percentual_vivido = (semanas_vividas / total_semanas_vida_teorica) * 100 if total_semanas_vida_teorica > 0 else 100

    anos_restantes = tempo_restante_delta.days / 365.25
    semanas_restantes = tempo_restante_delta.days / 7
    dias_restantes = tempo_restante_delta.days
    horas_restantes = tempo_restante_delta.total_seconds() / 3600
    segundos_restantes = int(tempo_restante_delta.total_seconds())

    anos_da_vida = []
    for ano_idade in range(expectativa_vida_anos):
        semanas_do_ano = [{'status': 'passada' if (ano_idade * 52 + semana_no_ano) < semanas_vividas else 'futura'} for
                          semana_no_ano in range(52)]
        anos_da_vida.append({'idade': ano_idade + 1, 'semanas': semanas_do_ano})

    h_media_trabalho = (h_trabalho_dia * dias_trabalho_semana) / 7
    h_media_estudo = (h_estudo_dia * dias_estudo_semana) / 7
    h_media_treino = (h_treino_dia * dias_treino_semana) / 7
    h_media_familia = (h_familia_dia * dias_familia_semana) / 7

    # Gráfico de Rosca (24 Horas)
    horas_dia_alocadas = h_media_trabalho + h_media_estudo + h_media_treino + h_media_familia + h_desperdicado_dia + h_sono_dia
    horas_outros_dia = 24 - horas_dia_alocadas if (24 - horas_dia_alocadas) > 0 else 0
    dados_grafico_dia = {
        'labels': ['Trabalho', 'Estudo', 'Treino', 'Família', 'Desperdiçado', 'Sono', 'Outras Atividades'],
        'data': [round(h_media_trabalho, 2), round(h_media_estudo, 2), round(h_media_treino, 2),
                 round(h_media_familia, 2), round(h_desperdicado_dia, 2), h_sono_dia, round(horas_outros_dia, 2)]
    }

    # Cálculos de tempo total de vida
    horas_por_ano = 24 * 365.25
    total_horas_trabalho = h_media_trabalho * 365.25 * expectativa_vida_anos
    total_horas_estudo = h_media_estudo * 365.25 * expectativa_vida_anos
    total_horas_treino = h_media_treino * 365.25 * expectativa_vida_anos
    total_horas_familia = h_media_familia * 365.25 * expectativa_vida_anos
    total_horas_desperdicado = h_desperdicado_dia * 365.25 * expectativa_vida_anos
    total_horas_sono = h_sono_dia * 365.25 * expectativa_vida_anos

    anos_desperdicados = total_horas_desperdicado / horas_por_ano
    anos_trabalho = total_horas_trabalho / horas_por_ano
    anos_estudo = total_horas_estudo / horas_por_ano
    anos_familia = total_horas_familia / horas_por_ano
    anos_treino = total_horas_treino / horas_por_ano
    anos_sono = total_horas_sono / horas_por_ano

    dados_grafico_vida = {
        'labels': ["Desperdiçado", "Trabalho", "Estudo", "Família", "Treino", "Sono"],
        'data': [round(anos_desperdicados, 2), round(anos_trabalho, 2), round(anos_estudo, 2), round(anos_familia, 2),
                 round(anos_treino, 2), round(anos_sono, 2)]
    }

    # Gráfico de Distribuição
    horas_registradas_vida = total_horas_trabalho + total_horas_estudo + total_horas_treino + total_horas_familia + total_horas_desperdicado + total_horas_sono
    horas_outros_vida = (expectativa_vida_anos * horas_por_ano) - horas_registradas_vida
    anos_outros = horas_outros_vida / horas_por_ano if horas_outros_vida > 0 else 0

    dados_grafico_distribuicao = {
        'labels': ['Sua Vida'],
        'datasets': [
            {'label': 'Tempo Desperdiçado', 'data': [round(anos_desperdicados, 2)], 'backgroundColor': '#EF4444'},
            {'label': 'Trabalho', 'data': [round(anos_trabalho, 2)], 'backgroundColor': '#F59E0B'},
            {'label': 'Estudo', 'data': [round(anos_estudo, 2)], 'backgroundColor': '#3B82F6'},
            {'label': 'Família', 'data': [round(anos_familia, 2)], 'backgroundColor': '#10B981'},
            {'label': 'Treino', 'data': [round(anos_treino, 2)], 'backgroundColor': '#8B5CF6'},
            {'label': 'Sono', 'data': [round(anos_sono, 2)], 'backgroundColor': '#6366F1'},
            {'label': 'Outros', 'data': [round(anos_outros, 2)], 'backgroundColor': '#6B7280'}
        ]
    }

    tabela_resumo = {"Tempo de Sono": converter_horas_para_tempo(total_horas_sono),
                     "Tempo Desperdiçado": converter_horas_para_tempo(total_horas_desperdicado),
                     "Tempo no Trabalho": converter_horas_para_tempo(total_horas_trabalho),
                     "Tempo de Estudo": converter_horas_para_tempo(total_horas_estudo),
                     "Tempo de Treino": converter_horas_para_tempo(total_horas_treino),
                     "Tempo com a Família": converter_horas_para_tempo(total_horas_familia)}
    horas_restantes_familia = h_media_familia * (tempo_restante_delta.days)
    reflexao_familia = converter_horas_para_tempo(horas_restantes_familia)

    contexto = {
        'anos_da_vida': anos_da_vida, 'percentual_vivido': f"{percentual_vivido:.2f}",
        'anos_restantes': f"{anos_restantes:.2f}", 'semanas_restantes': f"{semanas_restantes:,.0f}",
        'dias_restantes': f"{dias_restantes:,.0f}", 'horas_restantes': f"{horas_restantes:,.0f}",
        'segundos_restantes': segundos_restantes, 'tabela_resumo': tabela_resumo, 'reflexao_familia': reflexao_familia,
        'dados_grafico_dia': dados_grafico_dia,
        'dados_grafico_distribuicao': dados_grafico_distribuicao, 'dados_grafico_vida': dados_grafico_vida
    }

    return render_template('resultado.html', **contexto)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
