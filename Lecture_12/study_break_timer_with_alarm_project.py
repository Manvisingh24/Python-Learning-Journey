import streamlit as st
import time
import winsound 

def beep (frequency = 1000, duration = 500):
    winsound.Beep (frequency, duration)

def countdown (t, phase):
    placeholder = st.empty()

    while t:
        mins, secs = divmod(t, 60)
        timer = f"{mins:02d} : {secs:02d}"
        placeholder.markdown(f"### {phase} : {timer}")

        if t == 10:
            beep(600, 1000)
        time.sleep(1)
        t-=1

    placeholder.markdown(f"### {phase} Over!")
    beep (800, 1500)

def run_timer(study_time, break_time, cycles):
    for cycle in range (1, cycles+1):
        st.success (f"Cycle {cycles} : study for {study_time} minutes")
        countdown(study_time*60, "Study Time")

        st.warning ("Study finished! Take a break.")
        countdown (break_time*60, "Break Time")

        st.info ("Break finished! Back to study.")

        st.balloons()
        st.success ("All cycles completed. Great work")

st.title ("Study - Break Timer with Alarm")
study_time = st.number_input ("Enter study time (minutes): ", min_value = 1, value = 1)
break_time = st.number_input ("Enter break time (minutes): ", min_value = 1, value = 1)
cycles = st.number_input("Enter number of cycles: ", min_value = 1, value = 1)

if st.button ("Start timer"):
    run_timer (study_time, break_time, cycles)