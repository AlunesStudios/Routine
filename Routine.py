import streamlit as st
st.header("Senula Totamuna - Grade 8 Routine", divider="blue")

data = {
    "Time_Monday": ["5:30am - 6:00am", "6:10am - 6:45am", "7:30am - 1:50pm", "2:05pm - 5:00pm", "5:30pm - 6:00pm", "6:05pm - 7:05pm", "7:05pm - 8:05pm", "8:05pm - 8:30pm"],
    "Monday": ["Wake Up & Get Dressed", "Eat Breakfast", "School", "Karate", "Eat Dinner", "Homework", "Study", "Start Sleeping"],
    "Time_Tuesday": ["5:30am - 6:00am", "6:10am - 6:45am", "7:30am - 1:50pm", "2:20pm - 3:00pm", "3:00pm - 4:00pm", "5:00pm - 6:00pm", "6:00pm - 7:00pm", "7:00pm - 8:05pm"],
    "Tuesday" : ["Wake Up & Get Dressed", "Eat Breakfast", "School", "Eat Lunch", "Leisure", "Homework","Study", "Sleep"],
    "Time_Wednesday": ["5:30am - 6:00am", "6:10am - 6:45am", "7:30am - 1:50pm", "2:05pm - 5:00pm", "5:30pm - 6:00pm", "6:05pm - 7:05pm", "7:05pm - 8:05pm", "8:05pm - 8:30pm"],
    "Wednesday": ["Wake Up & Get Dressed", "Eat Breakfast", "School", "Karate", "Eat Dinner", "Homework", "Study", "Start Sleeping"],
    "Time_Thursday": ["5:30am - 6:00am", "6:10am - 6:45am", "7:30am - 1:50pm", "2:15pm - 4:15pm", "4:50pm - 5:20pm", "5:20pm - 6:00pm", "6:20pm - 7:00pm", "7:00pm - 8:05pm"],
    "Thursday": ["Wake Up & Get Dressed", "Eat Breakfast", "School", "Robotics", "Eat Dinner", "Homework", "Study", "Start Sleeping"],
    "Time_Friday": ["5:30am - 6:00am", "6:10am - 6:45am", "7:30am - 1:50pm", "2:20pm - 3:00pm", "3:00pm - 4:00pm","5:00pm - 6:00pm", "6:00pm - 7:00pm", "7:00pm - 8:05pm"],
    "Friday": ["Wake Up & Get Dressed", "Eat Breakfast", "School", "Eat Lunch", "Leisure", "Homework", "Study","Sleep"],
}
st.table(data)

st.write("© 2025 Senula Totamuna. All rights reserved.")