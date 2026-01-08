# Python Alarm Clock
import time
import datetime
import pygame

# alarm time parameter will be a string representation of a time
def set_alarm(alarm_time):
    print(f"Alarm set for {alarm_time}")
    sound_file = "my_music.mp3"
    is_running = True

    while is_running:

        # we will get the hours, minutes, and seconds of the date and time
        # and storing it in current_time
        current_time = datetime.datetime.now().strftime("%H:%M:%S")
        print(current_time)

        if current_time == alarm_time:
            print("WAKE UP!")

            pygame.mixer.init()
            pygame.mixer.music.load(sound_file)
            pygame.mixer.music.play()

            # if our song is busy (playing), we will call the sleep method
            while pygame.mixer.music.get_busy():
                time.sleep(1)


            is_running = False

        time.sleep(1)

if __name__ == "__main__":
    alarm_time = input("Enter the alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)