import matplotlib.pyplot as plt

from mplsoccer import Pitch, VerticalPitch

pitch = Pitch(pitch_color='grass', line_color='white',
              stripe=True)  # optional stripes
fig, ax = pitch.draw()
plt.show()


