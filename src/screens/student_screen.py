import streamlit as st
from src.components.header import header_dashboard
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.components.footer import footer_dashboard
import numpy as np
from PIL import Image
from src.pipelines.face_pipeline import predict_attendance, get_face_embeddings, train_classifier
from src.pipelines.voice_pipeline import get_voice_embedding
from src.database.db import get_all_students, create_student, get_student_subjects, get_student_attendance, unenroll_student_from_subject
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card
import time

def student_dashboard():
    student_data = st.session_state["student_data"]
    student_id = student_data["student_id"]

    c1, c2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with c1:
        header_dashboard()
    with c2:
        st.subheader(f"Welcome {student_data['name']}!")
        if st.button("Logout", type="secondary", key="loginbackbtn", shortcut="control+backspace"):
            st.session_state["is_logged_in"] = False
            del st.session_state["student_data"]
            st.rerun()
    
    st.space()

    c1, c2 = st.columns(2)

    with c1:
        st.header("Your Enrolled Subjects")
    with c2:
        if st.button("Enroll in Subject", type="primary", width="stretch"):
            enroll_dialog()
    
    st.divider()

    with st.spinner("Loading your subjects..."):
        subjects = get_student_subjects(student_id)
        logs = get_student_attendance(student_id)
    
    
    status_map = {}

    # Calculate attendance statistics
    for log in logs:
        sid = log["subject_id"]

        if sid not in status_map:
            status_map[sid] = {"total": 0, "attended": 0}

        status_map[sid]["total"] += 1

        if log.get("is_present"):
            status_map[sid]["attended"] += 1

    # Display enrolled subjects
    cols = st.columns(2)

    for i, sub_node in enumerate(subjects):
        sub = sub_node["subjects"]
        sid = sub["subject_id"]

        status = status_map.get(sid, {"total": 0, "attended": 0})

        def unenroll_btn(button_key, subject_id=sid, subject_name=sub["name"]):
            if st.button(
                "Unenroll from this course",
                icon=":material/delete_forever:",
                type="tertiary",
                width="stretch",
                key=button_key
            ):
                unenroll_student_from_subject(student_id, subject_id)
                st.toast(f"Successfully unenrolled from {subject_name}!")
                st.rerun()

        with cols[i % 2]:
            subject_card(
                name=sub["name"],
                code=sub["subject_code"],
                section=sub["section"],
                stats=[
                    ("🗓️", "Total", status["total"]),
                    ("✅", "Attended", status["attended"])
                ],
                footer_callback=unenroll_btn,
                key=f"unenroll_{sid}"
            )

    footer_dashboard()


def student_screen():
    style_background_dashboard()
    style_base_layout()

    if "show_registration" not in st.session_state:
        st.session_state["show_registration"] = False

    if "student_data" in st.session_state:
        student_dashboard()
        return

    c1, c2 = st.columns(2, vertical_alignment="center", gap="xxlarge")

    with c1:
        header_dashboard()
    with c2:
        if st.button("Go back to Home", type="secondary", key="loginbackbtn", shortcut="control+backspace"):
            st.session_state["login_type"] = None
            st.rerun()

    st.markdown("""
                <h2 style="color: black; text-align: center;">Login with FaceID</h2>
            """, unsafe_allow_html=True)
    
    st.space()
    st.space()
    
    photo_source = st.camera_input("Position your face in the center")

    if photo_source:
        img = np.array(Image.open(photo_source))
        
        with st.spinner("AI is scanning..."):
            detected, all_ids, num_faces = predict_attendance(img)

            if num_faces == 0:
                st.warning("Face not found!")
            elif num_faces > 1:
                st.warning("Multiple faces found!")
            else:
                if detected:
                    student_id = list(detected.keys())[0]
                    all_students = get_all_students()

                    student = next((s for s in all_students if s["student_id"] == student_id), None)

                    if student:
                        st.session_state["is_logged_in"] = True
                        st.session_state["user_role"] = "student"
                        st.session_state["student_data"] = student
                        st.toast(f"Welcome back {student['name']} !")
                        time.sleep(1)
                        st.rerun()
                else:
                    st.info("Face not recognised! You might be a new student.")
                    st.session_state["show_registration"] = True
    if st.session_state["show_registration"]:
        with st.container(border=True):
            st.header("Register new profile")
            new_name = st.text_input("Enter your name", placeholder="Eg: Daniel Scott")

            st.subheader("Optional: Voice Enrollment")
            st.info("Enroll for voice only attendance")

            audio_data = None

            try:
                audio_data = st.audio_input("Record a short phrase like 'I am present. My name is xyz'")
            except Exception:
                st.error("Failed to record audio!")

            if st.button("Create Account", type="primary"):
                if new_name:
                    with st.spinner("Creating profile..."):
                        img = np.array(Image.open(photo_source))
                        encodings = get_face_embeddings(img)

                        if encodings:
                            face_emb = encodings[0].tolist()

                            voice_emb = None
                            if audio_data:
                                voice_emb = get_voice_embedding(audio_data.read())
                            
                            response_data = create_student(new_name, face_embedding=face_emb, voice_embedding=voice_emb)

                            if response_data:
                                train_classifier()
                                st.session_state["show_registration"] = False
                                st.session_state["is_logged_in"] = True
                                st.session_state["user_role"] = "student"
                                st.session_state["student_data"] = response_data[0]
                                st.toast(f"Profile created successfully! Hi {new_name} !")
                                time.sleep(1)
                                st.rerun()
                        else:
                            st.error("Couldn't capture your facial features!")
                else:
                    st.warning("Please enter your name")
    
    footer_dashboard()
