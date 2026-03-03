import dash
from dash import dcc, html
from dash.dependencies import Output, Input
import psutil
import plotly.graph_objs as go

app = dash.Dash(__name__, suppress_callback_exceptions=True)
app.title = "System Monitoring Dashboard"

app.layout = html.Div([
    html.H1(" Real-time System Dashboard", style={'textAlign': 'center'}),
    dcc.Interval(id='update-interval', interval=1000, n_intervals=0),
    html.Div([
        dcc.Graph(id='cpu-usage'),
        dcc.Graph(id='memory-usage'),
        dcc.Graph(id='disk-usage'),
        dcc.Graph(id='network-usage'),
    ])
])

@app.callback(
    Output('cpu-usage', 'figure'),
    Output('memory-usage', 'figure'),
    Output('disk-usage', 'figure'),
    Output('network-usage', 'figure'),
    Input('update-interval', 'n_intervals')
)
def update_metrics(n):
    cpu_percent = psutil.cpu_percent(interval=None)
    cpu_fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=cpu_percent,
        title={'text': "CPU Usage (%)"},
        gauge={'axis': {'range': [0, 100]}, 'bar': {'color': "red"}}
    ))

    memory = psutil.virtual_memory()
    mem_fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=memory.percent,
        title={'text': "RAM Usage (%)"},
        gauge={'axis': {'range': [0, 100]}, 'bar': {'color': "blue"}}
    ))

    disk = psutil.disk_usage('/')
    disk_fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=disk.percent,
        title={'text': "Disk Usage (%)"},
        gauge={'axis': {'range': [0, 100]}, 'bar': {'color': "green"}}
    ))

    net_io = psutil.net_io_counters()
    net_fig = go.Figure(data=[
        go.Bar(name="Bytes Sent", x=["Network"], y=[net_io.bytes_sent / (1024 * 1024)]),
        go.Bar(name="Bytes Recv", x=["Network"], y=[net_io.bytes_recv / (1024 * 1024)]),
    ])
    net_fig.update_layout(title="Network Usage (MB)", barmode='group')

    return cpu_fig, mem_fig, disk_fig, net_fig

if __name__ == '__main__':
    app.run(debug=True)
