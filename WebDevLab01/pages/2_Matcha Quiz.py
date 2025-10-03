import streamlit as st

st.title("Matcha Quiz!")
st.write ("Test your matcha knowledge!")
st.image("WebDevLab01/Images/matcha.jpg")

score = 0

#new - multiple choice
q1 = st.radio( 
    "How much caffeine does a teaspoon of matcha powder supply to the body?",
    ["70 mg", "50 mg", "100 mg", "10 mg"]
)

if q1 == "70 mg":
    score += 1
    
#new - selectbox
q2 = st.selectbox("What color green is a good indicator of matcha quality?",
                  ["dull", "dark", "vibrant"]
)

if q2 == "vibrant":
    score += 1


st.image("WebDevLab01/Images/matcha colors.jpg")
    
#new - multiselect
q3 = st.multiselect(
    "Matcha originated in ___ but became popular in ____",
    ["Korea", "Japan", "China"]
)

if "Korea" in q3 and "Japan" in q3:
    score += 1
    
q4 = st.multiselect(
    "What makes matcha unique in its calming but energetic boost to the body? *Hint - Pick two:",
    ["increases cortisol", "contains L-theanine", "contains caffeine"]
)

if "contains L-theanine" in q4 and "contains caffeine" in q4:
    score += 1
    
q5 = st.radio(
    "True or False: Matcha can be made into dessert",
    ["Yes", "No"]
)
st.image("WebDevLab01/Images/matcha dessert.jpg")

if q5 == "Yes":
    score += 1

#submit button
if st.button("Submit Quiz"):
    st.success(f"You got {score}/5 correct!")

    if score == 5:
        st.balloons() #new - balloon celebration
        st.write("Matcha Master!")

    elif score >= 3:
        st.write("Nice job!")

    else:
        st.write("Keep Learning!")
