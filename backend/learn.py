import streamlit as st
import pandas as pd


st.title("Result Check ")
st.write("Enter youe roll no")


data = pd.read_csv("database.csv")


roll_no = st.number_input("Enter your Roll Number:", min_value=0, step=0)


if st.button("Result Dekho"):
    result = data[data['roll_no'] == roll_no]

    if len(result) > 0:
        name = result.iloc[0]['name']
        maths = result.iloc[0]['maths']
        english = result.iloc[0]['english']
        science = result.iloc[0]['science']

        total = maths + english + science
        percentage = total / 3

        if percentage >= 30:
            status = "PASS"
        else:
            status = "FAIL"

        
        st.success("Result Mil Gaya!")
        st.write(f"**Name:** {name}")
        st.write(f"**Roll No:** {roll_no}")
        st.write(f"**Maths:** {maths}")
        st.write(f"**English:** {english}")
        st.write(f"**Science:** {science}")
        st.write(f"**Total:** {total} / 300")
        st.write(f"**Percentage:** {percentage}")
        st.write(f"**Result:** {status}")

        
        final_result = f"""Name: {name}
Roll No: {roll_no}
Maths: {maths}
English: {english}
Science: {science}
Total: {total} / 300
Percentage: {percentage}
Result: {status}
"""

        st.download_button(
            label="Result Download(TXT)",
            data=final_result,
            file_name="result.txt"
        )
    else:
        st.error("Sorry! not valid")