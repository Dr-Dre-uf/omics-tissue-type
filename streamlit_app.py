import streamlit as st
from fusion_tools.visualization import Visualization
from fusion_tools.components import SlideMap, OverlayOptions, PropertyPlotter, PropertyViewer
from fusion_tools.handler.dsa_handler import DSAHandler
import socket

def find_available_port(start_port=8050):
    """
    Finds an available port starting from the given start_port.
    """
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    while True:
        try:
            sock.bind(('localhost', start_port))
            return start_port
        except OSError:
            start_port += 1

def get_properties(item_id):
    """
    Placeholder function to simulate getting properties from fusion_tools.
    Replace this with actual code to extract properties using the fusion_tools API.
    """
    # In a real implementation, you would call fusion_tools methods here
    # to get the properties for the given item_id.
    if item_id == '6495a4df3e6ae3107da10dc2':
        return {'property1': 'value1', 'property2': 10, 'property3': True}
    elif item_id == '64d3c6f3287cfdce1e9c4d88':
        return {'property1': 'value2', 'property2': 20, 'property3': False}
    else:
        return {}

def main():
    st.title("Fusion Tools Visualization")

    dsa_url = 'http://ec2-3-230-122-132.compute-1.amazonaws.com:8080/api/v1'
    item_ids = [
        '6495a4df3e6ae3107da10dc2',
        '64d3c6f3287cfdce1e9c4d88'
    ]

    dsa_handler = DSAHandler(
        girderApiUrl=dsa_url
    )

    dsa_tileservers = [dsa_handler.get_tile_server(i) for i in item_ids]

    available_port = find_available_port()
    st.write(f"Fusion Tools visualization will attempt to launch on port: {available_port}")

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

    try:
        vis_session.start()
        visualization_url = f"http://localhost:{available_port}"
        st.markdown(f"[Launch Visualization]({visualization_url})")

    except OSError as e:
        st.error(f"Error starting visualization: {e}")
        st.write("Another application may be using the specified port.  Please try again.")


if __name__ == "__main__":
    main()