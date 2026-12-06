
import dlib
import numpy as np
import face_recognition_models
import streamlit as st

from src.database.db import get_all_students


@st.cache_resource
def load_dlib_models():
    detector = dlib.get_frontal_face_detector()

    sp = dlib.shape_predictor(
        face_recognition_models.pose_predictor_model_location()
    )

    facerec = dlib.face_recognition_model_v1(
        face_recognition_models.face_recognition_model_location()
    )

    return detector, sp, facerec


def get_face_embeddings(image_np):

    detector, sp, facerec = load_dlib_models()

    # Ensure RGB, uint8 and contiguous memory.
    image_np = np.ascontiguousarray(
        image_np.astype(np.uint8)
    )

    faces = detector(image_np, 1)

    encodings = []

    for face in faces:

        shape = sp(image_np, face)

        face_descriptor = facerec.compute_face_descriptor(
            image_np,
            shape,
            1
        )

        encodings.append(np.array(face_descriptor))

    return encodings


@st.cache_resource
def get_trained_model():
    X = []
    y = []

    student_db = get_all_students()

    if not student_db:
        return None

    for student in student_db:
        embedding = student.get("face_embedding")

        if embedding is not None and len(embedding) > 0:
            X.append(np.array(embedding))
            y.append(student["student_id"])

    if not X:
        return None

    return {
        "X": np.array(X),
        "y": y
    }


def train_classifier():
    # Clear only the student embedding cache.
    get_trained_model.clear()

    model_data = get_trained_model()

    return model_data is not None



def predict_attendance(class_image_np):

    encodings = get_face_embeddings(class_image_np)

    detected_student = {}

    if not encodings:
        return detected_student, [], 0

    model_data = get_trained_model()

    if model_data is None:
        return detected_student, [], len(encodings)

    X_train = model_data["X"]
    y_train = np.array(model_data["y"])

    all_students = list(dict.fromkeys(y_train.tolist()))

    # Initial values: validate using actual classroom images.
    resemblance_threshold = 0.48
    ambiguity_margin = 0.05

    for encoding in encodings:

        # Calculate distances against all registered embeddings.
        distances = np.linalg.norm(X_train - encoding, axis=1)

        # Calculate one score for each student.
        student_scores = {}

        for student_id in all_students:

            student_distances = distances[y_train == student_id]

            # Average the closest 3 embeddings.
            closest_distances = np.sort(student_distances)[:3]

            student_scores[student_id] = np.mean(closest_distances)

        # Sort students by their identity-level scores.
        ranked_students = sorted(
            student_scores.items(),
            key=lambda item: item[1]
        )

        best_student, best_score = ranked_students[0]

        # Reject faces that don't sufficiently match.
        if best_score > resemblance_threshold:
            continue

        # Reject ambiguous matches.
        if len(ranked_students) > 1:

            second_best_score = ranked_students[1][1]

            if second_best_score - best_score < ambiguity_margin:
                continue

        detected_student[best_student] = True

    return detected_student, all_students, len(encodings)
