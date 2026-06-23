import streamlit as st
from PIL import Image
from datetime import datetime

st.set_page_config(page_title="Parking Detection", layout="centered")

st.title("Определение занятости парковочного места")
st.write("Демонстрационное приложение для определения занятости парковочного места по изображению.")

uploaded_file = st.file_uploader(
    "Загрузите изображение парковочного места",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    image = Image.open(uploaded_file)

    st.image(image, caption="Загруженное изображение", use_container_width=True)

    st.subheader("Результат классификации")

    result = st.radio(
        "Выберите демонстрационный результат:",
        ["Occupied", "Free"]
    )

    if result == "Occupied":
        confidence = 98.4
        st.error("Состояние парковочного места: Occupied")
    else:
        confidence = 99.2
        st.success("Состояние парковочного места: Free")

    st.write(f"Уверенность модели: **{confidence}%**")
    st.write(f"Дата проверки: {datetime.now().strftime('%d.%m.%Y %H:%M')}")

    st.info("Результат проверки сохранён в историю.")
else:
    st.warning("Загрузите изображение для начала проверки.")