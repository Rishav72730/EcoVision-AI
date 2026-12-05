import streamlit as st
import cv2
import pandas as pd
import tempfile
import os

from detection import detect_objects
from condition import detect_condition
from recommendation import get_recommendation


st.set_page_config(
    page_title="EcoVision AI",
    page_icon="♻️",
    layout="wide"
)


# ---------------- CSS Styling ----------------

st.markdown("""
<style>

.stApp {
    background-color: #eaf7ed;
    color: #1b3324;
}

h1, h2, h3 {
    color: #205c36 !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff;
    border-radius: 15px;
}

.stButton > button {
    background-color: #238b45;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 30px;
    font-weight: bold;
}

.stButton > button:hover {
    background-color: #176b34;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #ffffff;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #c9e4cf;
}

</style>
""", unsafe_allow_html=True)


# ---------------- Header ----------------

st.markdown("""
<h1 style="text-align:center; font-size:48px;">
    ♻️ EcoVision AI
</h1>

<h3 style="text-align:center;">
    Smart Waste Detection & Reusability Recommendation System
</h3>

<p style="text-align:center; color:#42634b;">
    Identify waste, analyze its condition and discover practical reuse ideas.
</p>
""", unsafe_allow_html=True)

st.divider()


# ---------------- Image Upload ----------------

st.info("""
📸 **Image Upload Guidelines**

- Maintain a small gap between each object.
- Avoid overlapping objects.
- Ensure all objects are clearly visible.
- Capture images in good lighting.
- Avoid blurry images.

Follow these guidelines for better detection results.
""")

uploaded_file = st.file_uploader(
    "Upload Waste Image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    image_bytes = uploaded_file.getvalue()

    st.markdown("""
    <h3 style="text-align:center;">
        Original Uploaded Image
    </h3>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 2, 1])

    with center:
        st.image(uploaded_file, use_container_width=True)


    # ---------------- Analyze Button ----------------

    left, center, right = st.columns([2, 1, 2])

    with center:
        analyze = st.button(
            "Analyze Waste",
            use_container_width=True
        )


    # ---------------- Object Detection ----------------

    if analyze:

        st.session_state.pop("results", None)

        with st.spinner("Analyzing waste objects..."):

            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".jpg"
            ) as temp:

                temp.write(image_bytes)
                image_path = temp.name

            try:

                image, detections = detect_objects(image_path)

            finally:

                os.remove(image_path)


            if not detections:

                st.warning("No waste objects detected.")
                st.stop()


            results = []


            # ---------------- Condition & Recommendation ----------------

            progress = st.progress(0)

            for index, obj in enumerate(detections):

                material = obj["class_name"]

                analysis = detect_condition(
                    obj["cropped_image"],
                    material
                )

                result = get_recommendation(
                    material,
                    analysis
                )

                results.append({

                    "Object No.": obj["id"],

                    "Object Name": analysis.get(
                        "object_name", "Unknown"
                    ),

                    "Object Type": result["material"],

                    "Condition": analysis.get(
                        "condition", "Unknown"
                    ),

                    "Status": result["status"],

                    "Recommendation": result["recommendation"],

                    "Reuse Ideas": result["reuse_ideas"],

                    "Cropped Image": obj["cropped_image"]

                })

                progress.progress(
                    (index + 1) / len(detections)
                )


            progress.empty()

            st.session_state["results"] = results
            st.session_state["detected_image"] = image
            st.session_state["image_bytes"] = image_bytes


    # ---------------- Display Results ----------------

    if (
        "results" in st.session_state
        and st.session_state["image_bytes"] == image_bytes
    ):

        results = st.session_state["results"]

        st.divider()


        # ---------------- YOLO Detection Image ----------------

        st.markdown("""
        <h3 style="text-align:center;">
            YOLO Detection Results
        </h3>
        """, unsafe_allow_html=True)


        left, center, right = st.columns([1, 2, 1])

        with center:

            st.image(
                cv2.cvtColor(
                    st.session_state["detected_image"],
                    cv2.COLOR_BGR2RGB
                ),
                use_container_width=True
            )

            st.caption(
                "Bounding boxes show the original YOLO predictions. "
                "The individual analysis below shows the material "
                "verified by Gemini AI."
            )


        # ---------------- Detection Summary ----------------

        st.divider()

        st.subheader("Detection Summary")

        reusable = sum(
            obj["Status"] == "Reusable"
            for obj in results
        )

        waste = sum(
            obj["Status"] == "Waste"
            for obj in results
        )

        unknown = sum(
            obj["Status"] == "Unknown"
            for obj in results
        )


        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Objects", len(results))
        c2.metric("Reusable", reusable)
        c3.metric("Waste", waste)
        c4.metric("Unknown", unknown)


        # ---------------- Individual Object Cards ----------------

        st.divider()

        st.subheader("Individual Object Analysis")


        for i in range(0, len(results), 3):

            cols = st.columns(3)

            for col, obj in zip(cols, results[i:i+3]):

                with col:

                    with st.container(border=True):

                        st.markdown(
                            f"### Object {obj['Object No.']}"
                        )


                        # Cropped Object Image

                        left, center, right = st.columns([1, 3, 1])

                        with center:

                            st.image(
                                cv2.cvtColor(
                                    obj["Cropped Image"],
                                    cv2.COLOR_BGR2RGB
                                ),
                                use_container_width=True
                            )


                        st.write(
                            "**Object Name:**",
                            str(obj["Object Name"]).title()
                        )

                        st.write(
                            "**Material:**",
                            obj["Object Type"]
                        )

                        st.write(
                            "**Condition:**",
                            obj["Condition"]
                        )


                        # Status

                        if obj["Status"] == "Reusable":

                            color = "#d5f5df"
                            text_color = "#176b34"

                        elif obj["Status"] == "Waste":

                            color = "#fce0e0"
                            text_color = "#b22222"

                        else:

                            color = "#e5e7eb"
                            text_color = "#4b5563"


                        st.markdown(f"""
                        <div style="
                            background-color:{color};
                            color:{text_color};
                            padding:10px;
                            border-radius:8px;
                            text-align:center;
                            font-weight:bold;
                        ">
                            {obj["Status"]}
                        </div>
                        """, unsafe_allow_html=True)


                        # Recommendation

                        st.markdown("**Recommendation:**")

                        st.write(obj["Recommendation"])


                        # Reuse Ideas

                        if obj["Reuse Ideas"]:

                            with st.expander("Reuse Ideas"):

                                for idea in obj["Reuse Ideas"]:

                                    st.write("-", idea)


        # ---------------- Final Summary Table ----------------

        st.divider()

        st.subheader("Final Waste Summary")

        df = pd.DataFrame(results)

        st.dataframe(
            df[[
                "Object No.",
                "Object Type",
                "Status"
            ]],
            hide_index=True,
            use_container_width=True
        )


        st.caption(
            "Material verification and recommendations are AI-generated "
            "and may contain errors. "
            "Reusable means potentially reusable, not guaranteed safe."
        )


# ---------------- Footer ----------------

st.divider()

st.markdown("""
<p style="
    text-align:center;
    color:#42634b;
    font-size:14px;
">
    EcoVision AI | Towards a Cleaner and Greener Future
</p>
""", unsafe_allow_html=True)



# cd "E:\Projects\EcoVision AI"
# .\venv\Scripts\python.exe -m streamlit run app.py
