import streamlit as st
from src.pipelines.voice_pipeline import process_bulk_audio
from src.components.dialog_attendance_result import show_attendance_results
from src.database.config import supabase
from datetime import datetime
import pandas as pd


@st.dialog("Voice Attendance")
def voice_attendance_dialog(selected_subject_id):

    st.write("Record audio of students saying **I am present**")

    audio_data = st.audio_input("Record classroom audio")

    if st.button("Analyze Audio", width="stretch", type="primary"):

        if audio_data is None:
            st.warning("Please record audio before analyzing!")
            return

        with st.spinner("Processing audio recording..."):

            enrolled_res = (
                supabase.table('subject_students')
                .select("*, students(*)")
                .eq('subject_id', selected_subject_id)
                .execute()
            )

            enrolled_students = enrolled_res.data

            if not enrolled_students:
                st.warning("No students enrolled in this course!")
                return

            candidates_dict = {
                s["students"]["student_id"]: s["students"]["voice_embedding"]
                for s in enrolled_students
                if s.get("students") and s["students"].get("voice_embedding")
            }

            if not candidates_dict:
                st.warning(
                    "None of the enrolled students have registered their voice profiles!"
                )
                return

            audio_bytes = audio_data.read()

            detected_score = process_bulk_audio(
                audio_bytes, candidates_dict
            )

            # Prevent NoneType error
            if detected_score is None:
                detected_score = {}

            results = []
            attendance_to_log = []

            current_timestamp = datetime.now().strftime(
                "%Y-%m-%dT%H:%M:%S"
            )

            for node in enrolled_students:

                student = node["students"]

                score = detected_score.get(
                    student["student_id"], 0.0
                )

                is_present = score > 0

                results.append({
                    "Name": student["name"],
                    "ID": student["student_id"],
                    "Source": score if is_present else "-",
                    "Status": "✅ Present" if is_present else "❌ Absent"
                })

                attendance_to_log.append({
                    "student_id": student["student_id"],
                    "subject_id": selected_subject_id,
                    "time_stamp": current_timestamp,
                    "is_present": bool(is_present)
                })

            st.session_state["voice_attendance_results"] = (
                pd.DataFrame(results),
                attendance_to_log
            )

    if st.session_state.get("voice_attendance_results"):

        st.divider()

        df_results, logs = st.session_state["voice_attendance_results"]

        show_attendance_results(df_results, logs)
