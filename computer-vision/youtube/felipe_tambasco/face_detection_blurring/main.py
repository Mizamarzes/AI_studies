import cv2
import os
import mediapipe as mp
import argparse

webcamp = cv2.VideoCapture("http://10.168.176.30:4747/video")  # DroidCam por USB (compartir conexión)

def process_img(img, face_detection):
    H, W, _ = img.shape
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    face_results = face_detection.process(img_rgb)

    if face_results.detections is not None:
        for detection in face_results.detections:
            bbox = detection.location_data.relative_bounding_box

            x1, y1, w, h = bbox.xmin, bbox.ymin, bbox.width, bbox.height

            x1 = int(x1 * W)
            y1 = int(y1 * H)
            w = int(w * W)
            h = int(h * H)

            # recortar la caja a los bordes de la imagen
            x2 = min(W, x1 + w)
            y2 = min(H, y1 + h)
            x1 = max(0, x1)
            y1 = max(0, y1)

            # blur faces (proporcional al tamaño de la cara)
            if x2 > x1 and y2 > y1:
                ksize = (max(1, w // 4), max(1, h // 4))
                img[y1:y2, x1:x2, :] = cv2.blur(img[y1:y2, x1:x2, :], ksize)
    return img

argparse = argparse.ArgumentParser()

argparse.add_argument("--mode", default='webcam')
argparse.add_argument("--filepath", default=None)

args = argparse.parse_args()


output_dir = './output'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

# detect faces
mp_face_detection = mp.solutions.face_detection

with mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5) as face_detection:
    if args.mode in ['image']:
        img = cv2.imread(args.filepath)
        img = process_img(img, face_detection)

        # save image
        cv2.imwrite(os.path.join(output_dir, 'testImg_blurred.jpg'), img)
    elif args.mode in ['video']:
      
        cap = cv2.VideoCapture(args.filepath)
        ret, frame = cap.read()

        output_video = cv2.VideoWriter(os.path.join(output_dir, 'output.mp4'), cv2.VideoWriter_fourcc(*'mp4v'), 25, (frame.shape[1], frame.shape[0]))        
   

        while ret:
            img = process_img(frame, face_detection)
            output_video.write(img)

            ret, frame = cap.read()

        cap.release()
        output_video.release()

    elif args.mode in ['webcam']:
        cap = webcamp

        ret, frame = cap.read()
        while ret:
            frame = process_img(frame, face_detection)

            cv2.imshow('Face Detection Blurring', frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

            ret, frame = cap.read()

        cap.release()
        cv2.destroyAllWindows()
