from operator import truediv

from pygame import *
import sounddevice as sd
import scipy.io.wavfile as wav

fs = 44100

recording = None
is_recording = False
voice_file = "voice_record.wav"
minus_track = "MinusDuHast.mp3"

background_file = "background.jpg"
init()
mixer.music.set_volume(0.5)
window_size = 1200,600
window = display.set_mode(window_size)

background = image = image.load(background_file).convert()
background = transform.scale(background, window_size)

clock = time.Clock()
font.init()
font_big = font.SysFont("Arial",32)

btn_rect = Rect(425, 250, 350, 80)
rect_color = "white"
btn_text = "Запис"

def start_voice_record():
    global recording
    recording = sd.rec(int(fs * 5), samplerate = fs, channels = 1 , dtype = "int16")

def stop_voice_record():
    global recording
    sd.stop()
    if recording is not None:
        wav.write(voice_file, fs, recording )

def play_song_and_voice_toghether():
    mixer.music.load(minus_track)
    mixer.music.play()
    voice_sound = mixer.Sound(voice_file)
    voice_sound.play()

while True:
    for e in event.get():
        if e.type == MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(e.pos):
                if not is_recording:
                    rect_color = "red"
                    btn_text = "Стоп та прослухати"
                    is_recording = True
                    mixer.music.load(minus_track)
                    mixer.music.play()
                    start_voice_record()
                else:
                    rect_color = "white"
                    btn_text = "Запис"
                    is_recording = False
                    stop_voice_record()
                    play_song_and_voice_toghether()

        if background is not None :
            window.blit(background, (0, 0))
        else:
            window.fill('gray')
            draw.rect(window,rect_color, btn_rect,)
        text_surface = font_big.render(btn_text,True,"black")
        window.blit(text_surface, (btn_rect.x + 20,btn_rect.y +25 ))
        display.update()
        clock.tick(30)