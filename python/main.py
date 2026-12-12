# SPDX-FileCopyrightText: Copyright (C) Arduino s.r.l. and/or its affiliated companies
#
# SPDX-License-Identifier: MPL-2.0
from arduino.app_bricks.web_ui import WebUI
from arduino.app_utils import App, Bridge, Frame
import numpy as np
import time
import threading

ui=WebUI()
def handle_ui_input(client_id, data):
    print("recieved: ",client_id, data, flush=True)
    ui.send_message("debug_log", data)
    threading.Thread(target=run_animation, daemon=True).start()



# Define a 2D numpy array of brightness values for the 8x13 LED matrix (X shape)
frame_array = np.array(
    [[0]*13]*8,
    dtype=np.uint8,
)
def run_animation(event):
    for i in range(8):
        for j in range(13):
            if frame_array[i][j]<=7:
                frame_array[i][j]+=1
                if j>0:
                    frame_array[i][j-1]-=1
            frame_bytes = Frame(frame_array).to_board_bytes()  # Convert the Frame instance to bytes format suitable for transmission

            Bridge.call("draw", frame_bytes)
            time.sleep(0.1)




ui.on_message("ui_input", handle_ui_input)

App.run()
