import streamlit as st
from api_calling_11 import intro_generator, quiz_generator, question_generator, exam_style_Q_generator, interview_style_Q_generator

st.title("My Exam Friend :mortar_board:", anchor = False)
st.markdown("An AI-powered study assistant that helps CSE students for quick revision, exam preperation using quizzes, short questions.")
st.divider()

with st.sidebar:
    st.header("Here bro !!! Here :books:")
    
    # topic suggestion for user
    topic_suggestion = ["C programming", "C++", "Python", "Java", "Binary Search", "Bubble Sort", "DIjkstra Algorithm",
             "Merge Sort", "Quick Sort", "BFS", "DFS", "FCFS", "SJF", "Bankers Algorithm"]
    topic = st.selectbox(
        "Enter your topic name ",
        options = topic_suggestion,
        index = None,
        placeholder = "Example: Binary Search",
        accept_new_options = True,
        filter_mode = "prefix"
    )
    if topic:
        topic = topic.lower().strip()
        #st.subheader(topic.upper())
        if topic in topic_suggestion:
            st.write(topic)
        else:
            st.write(f"You Searched for: {topic}")

    # question type selection
    question_type_selection = st.selectbox("Question Type Selection",
                                           ("Introduction about topic", "MCQ Quiz", "Short Question", "MCQ + Short Question", 
                                            "Exam-Style Question", "Interview Question"),
                                           placeholder = "Short Question",
                                           index = None
                                           )
    st.write(f"Your select: {question_type_selection}")
    button_pressed = st.button("Generate using AI", type= "primary")
    


# after button pressed
if button_pressed:
    if not topic:
        st.error("Select topic name")
    if not question_type_selection:
        st.error("Select Question Type")
    if topic and question_type_selection:

        # Introduction about topic
        if question_type_selection == "Introduction about topic":
            with st.container(border = True):
                st.subheader ("Introduction about topic...")
                with st.spinner("Your Introduction about topic is being prepared for Quick revision. Please Wait."):
                    generate_quiz = intro_generator(topic)
                    st.markdown(generate_quiz)

        # Quiz
        if question_type_selection == "MCQ Quiz":
            with st.container(border = True):
                st.subheader ("Quiz for your preparation...")
                with st.spinner("Your Quiz is being prepared for better practice. Please Wait."):
                    generate_quiz = quiz_generator(topic)
                    st.markdown(generate_quiz)

        

        # short question
        if question_type_selection == "Short Question":
            with st.container(border = True):
                st.subheader("Short Question for your preperation...")
                with st.spinner("Your Question is being prepared for better practice. Please Wait."):
                    generate_question = question_generator(topic)
                    st.markdown(generate_question)

    
        # MCQ + Short Question
        if question_type_selection == "MCQ + Short Question":
            with st.container(border = True):
                st.subheader ("Quiz for your preparation...")
                with st.spinner("Your Quiz is being prepared for better practice. Please Wait."):
                    generate_quiz = quiz_generator(topic)
                    st.markdown(generate_quiz)
            st. divider()
            with st.container(border = True):
                st.subheader("Short Question for your preperation...")
                with st.spinner("Your Question is being prepared for better practice. Please Wait."):
                    generate_question = question_generator(topic)
                    st.markdown(generate_question)
        
        # Exam-Style Question
        if question_type_selection == "Exam-Style Question":
            with st.container(border = True):
                st.subheader("Exam-Style Question for your preperation...")
                with st.spinner("Your Question is being prepared for better practice. Please Wait."):
                    generate_question = exam_style_Q_generator(topic)
                    st.markdown(generate_question)
        
        # Interview Question
        if question_type_selection == "Interview Question":
            with st.container(border = True):
                st.subheader("Interview Question for your preperation...")
                with st.spinner("Your Question is being prepared for better practice. Please Wait."):
                    generate_question = interview_style_Q_generator(topic)
                    st.markdown(generate_question)


# streamlit run app_11.py
# for stop: ctrl + c

