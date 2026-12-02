from dash import Dash,dcc, html, Input, Output
import pandas as pd
import plotly.express as px

df = pd.read_csv('ecommerce_estatistica.csv')
lista_notas = sorted(df['Nota'].unique())
options = [{'label': nota, 'value': nota} for nota in lista_notas]

def cria_graficos(selecao_notas):
    # Gráfico de Barra
    filtro_df = df[df['Nota'].isin(selecao_notas)]

    x = filtro_df['Nota'].value_counts().sort_index().index
    y = filtro_df['Nota'].value_counts().sort_index().values

    fig1 = px.bar(x=x, y=y, color_discrete_sequence=['#278f65'], opacity=1)
    fig1.update_layout(
        title='Filtro de Notas de Produtos',
        xaxis_title='Nota',
        yaxis_title='Quantidade',
        legend_title='Notas por quantidade',
        plot_bgcolor='rgb(243, 126, 155)',
        paper_bgcolor='rgb(243, 126, 155)',)
    
    #Histograma
    fig2 = px.histogram(filtro_df, x='N_Avaliações', nbins=50, color_discrete_sequence=['#278f65'], opacity=1)
    fig2.update_layout(
        title='Distribuição de Avaliações',
        xaxis_title='Número de Avaliações',
        yaxis_title='Frequência',
        plot_bgcolor='rgb(243, 126, 155)',
        paper_bgcolor='rgb(243, 126, 155)',
        )
    
    #Dispersão
    fig3 = px.scatter(filtro_df, x='N_Avaliações', y='Nota', color_discrete_sequence=['#278f65'], opacity=1)
    fig3.update_layout(
            title='Dispersão entre Número de Avaliações e Nota',
            xaxis_title='Número de Avaliações',
            yaxis_title='Nota',
            plot_bgcolor='rgb(243, 126, 155)',
            paper_bgcolor='rgb(243, 126, 155)',
            )
    #Pizza
    names = filtro_df['Qtd_Vendidos'].value_counts().sort_index().index
    value = filtro_df['Qtd_Vendidos'].value_counts().sort_index().values
    
    fig4 = px.pie(names=names, values=value, color_discrete_sequence=px.colors.qualitative.Bold)
    fig4.update_layout(
                title='Divisão de Quantidade de Produtos Vendidos por Faixa',
                yaxis_title='Quantidade',
                plot_bgcolor='rgb(243, 126, 155)',
                paper_bgcolor='rgb(243, 126, 155)',
                )
    
    return fig1, fig2, fig3, fig4

def cria_app():
    # Cria App
    app = Dash(__name__)

    app.layout= html.Div([
        html.H1("Dashboard Interativo"),
        html.Div('''
        Interatividade entre
        os dados.
        '''),
        html.Br(),
        html.H2("Gráfico de Notas e Quantidade Vendidos"),
        dcc.Checklist(
            id='id_selecao_nota',
            options=options,
            value=[lista_notas[0]],
        ),
        dcc.Graph(id='id_grafico_barra'),
        dcc.Graph(id='id_grafico_histograma'),
        dcc.Graph(id='id_grafico_dispersao'),
        dcc.Graph(id='id_grafico_densidade-sns')

    ])
    return app 

#Executa App
if __name__ == '__main__':
    app = cria_app()
    @app.callback(
        [
            Output('id_grafico_barra','figure'),
            Output('id_grafico_histograma',  'figure'),
            Output('id_grafico_dispersao',  'figure'),
            Output('id_grafico_densidade-sns',  'figure'),

        ],
        [Input('id_selecao_nota', 'value')]
    )
    def atualiza_grafico(lista_notas):
        fig1, fig2, fig3, fig4 = cria_graficos(lista_notas)
        return [fig1, fig2, fig3, fig4]
    app.run(debug=True, port=8050)