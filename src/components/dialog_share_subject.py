import streamlit as st
import segno
import io

@st.dialog("Share Class link")
def share_subject_dialog(sub_name, sub_code):
    app_domain = "snapclass-ai-powered-smart-attendance-system.streamlit.app"
    join_url = f"{app_domain}?join-code={sub_code}"

    st.header("Scan to Join")

    # QR Code
    qr = segno.make(join_url)
    out = io.BytesIO()
    qr.save(out, kind="png", scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            "<h3 style='text-align: center;'>Copy link</h3>",
            unsafe_allow_html=True
        )
        st.code(join_url, language="text")
        st.code(sub_code, language="text")
        st.info("Copy this link to share on WhatsApp or Email")
    
    with col2:
        st.markdown(
            "<h3 style='text-align: center;'>Scan to Join</h3>",
            unsafe_allow_html=True
        )
        st.image(out.getvalue(), width="stretch", caption="QRCODE to join the class")
