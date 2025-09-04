from fusion_tools.visualization import Visualization
from fusion_tools.components import SlideMap, OverlayOptions, PropertyPlotter, PropertyViewer
from fusion_tools.handler.dsa_handler import DSAHandler
import socket

def find_available_port(start_port=9000, end_port=9100):
    """Finds an available port within a given range."""
    for port in range(start_port, end_port):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            sock.bind(('0.0.0.0', port))  # Bind to all interfaces
            sock.close()
            return port
        except socket.error:
            pass  # Port is already in use
    return None  # No available port found

available_port = find_available_port()
if available_port is None:
    raise Exception("Could not find an available port between 9000 and 9100.")

dsa_url = 'http://ec2-3-230-122-132.compute-1.amazonaws.com:8080/api/v1'
item_ids = [
    '6495a4df3e6ae3107da10dc2',
    '64d3c6f3287cfdce1e9c4d88'
]

dsa_handler = DSAHandler(
    girderApiUrl=dsa_url
)

dsa_tileservers = [dsa_handler.get_tile_server(i) for i in item_ids]

vis_session = Visualization(
    tileservers=dsa_tileservers,
    linkage='col',
    components=[
        [
            [
                SlideMap(),
                OverlayOptions(),
                PropertyViewer(),
                PropertyPlotter()
            ],
            [
                SlideMap(),
                OverlayOptions(),
                PropertyViewer(),
                PropertyPlotter()
            ]
        ]
    ],
    app_options={
        'jupyter': False,
        'port': available_port
    }
)

vis_session.start()
print(f"Fusion Tools Visualization started on port: {available_port}")