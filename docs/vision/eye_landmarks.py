import argparse
from pathlib import Path

import cv2
import dlib


def show_eye_landmarks(model_path):
    detector = dlib.get_frontal_face_detector()
    predictor = dlib.shape_predictor(str(model_path))
    camera = cv2.VideoCapture(0)

    try:
        if not camera.isOpened():
            raise RuntimeError("웹캠을 열 수 없습니다.")

        while True:
            success, frame = camera.read()
            if not success:
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            for face in detector(gray_frame):
                landmarks = predictor(gray_frame, face)
                for index in range(36, 48):
                    point = landmarks.part(index)
                    cv2.circle(frame, (point.x, point.y), 2, (0, 255, 0), -1)

            cv2.imshow("Eye Landmarks", frame)
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="웹캠 영상에 눈 주변 특징점을 표시합니다.")
    parser.add_argument("--model", type=Path, required=True, help="dlib 68점 얼굴 랜드마크 모델 경로")
    args = parser.parse_args()
    if not args.model.is_file():
        parser.error(f"랜드마크 모델 파일을 찾을 수 없습니다. {args.model}")
    show_eye_landmarks(args.model)


if __name__ == "__main__":
    main()
