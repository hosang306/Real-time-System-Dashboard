import dash
from dash import dcc, html
from dash.dependencies import Output, Input
import psutil
import plotly.graph_objs as go

app= dash.Dash(__name__)
app.title="monitor"

app.layout=html.Div([
    html.H1(" Real-time System Dashboard", style={'textAlign': 'center'}),

    dcc.Interval(id='update-interval', interval=1000, n_intervals=0),

    html.Div([
        dcc.Graph(id='cpu_usage'),
        dcc.Graph(id='ram_usage'),
        dcc.Graph(id='disk_usage'),
        dcc.Graph(id='network_usage')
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
    cpu_percent=psutil.cpu_percent(interval=None)
    cpu_Fig=go.Figure(go.Indicator(
        mode="mode+number",
        value=cpu_percent,
        title={'text':'CPU usage (%)'},
        gauge={'axis': {'range' : [0,100]}, 'bar' : {'color' : "red"}}
    ))
    ram_percent=psutil.ram_percent()
    ram_Fig=go.Figure(go.Indicator(
        mode="mode+number",
        value=ram_percent,
        title={'text':'RAM usage (%)'},
        gauge={'axis': {'range' : [0,100]}, 'bar' : {'color' : "blue"}}
    ))
    disk_percent=psutil.disk_percent()
    disk_Fig=go.Figure(go.Indicator(
        mode="mode+number",
        value=disk_percent,
        title={'text':'DISK usage (%)'},
        gauge={'axis': {'range' : [0,100]}, 'bar' : {'color' : "green"}}
    ))
    network=psutil.net_io_counters()
    net_fig=go.Figure(data=[
        go.bar(name="byte sent", x=["network"], y=[network.bytes_sent/(1024*1024)]),
        go.bar(name="byte recvrecv", x=["network"], y=[network.bytes_recv/(1024*1024)])
    ])

    net_fig.update_layout(title="network usage (MB)", barmode='group')

    return cpu_Fig,ram_Fig,disk_Fig,net_fig

if __name__ == '__main__':
    app.run(debug=True)