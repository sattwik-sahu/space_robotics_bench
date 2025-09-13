import zmq
import ormsgpack
import cv2
import numpy as np


def main():
    # ZMQ context
    context = zmq.Context()

    # Create SUB socket
    socket = context.socket(zmq.SUB)
    socket.connect("tcp://localhost:8000")

    # Subscribe to all topics (empty string = all)
    socket.setsockopt_string(zmq.SUBSCRIBE, "")

    print("Subscriber connected on tcp://localhost:8000")

    while True:
        try:
            # Receive serialized message
            msg = socket.recv()

            # Deserialize using ormsgpack
            data = ormsgpack.unpackb(
                msg,
                # option=ormsgpack.OPT_PASSTHROUGH_ENUM,  # allows numpy arrays
            )

            # Print data (will show dicts, arrays, scalars, etc.)
            print("Received:", type(data))
            # if isinstance(data, dict):
            #     for k, v in data.items():
            #         if hasattr(v, "shape"):  # numpy array
            #             print(f"  {k}: ndarray shape={v.shape}, dtype={v.dtype}")
            #         else:
            #             print(f"  {k}: {v}")
            # else:
            print(data.keys())
            cv2.imshow("Camera", np.array(data["image_rgb"], dtype=np.uint8))
            cv2.waitKey(1)

        except KeyboardInterrupt:
            print("\nShutting down subscriber...")
            cv2.destroyAllWindows()
            break


if __name__ == "__main__":
    main()
