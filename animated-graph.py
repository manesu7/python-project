from PIL import Image
import matplotlib.pyplot as plt

fig = plt.figure(figsize=(6,5))
plt.bar(['option A', 'option B', 'option C'], [5, 1, 10])

plt.show();

console_sales = {
  2020: (('Switch', 'XBox', 'Playstation'),(1.549, 0, 0)),
  2021: (('Switch', 'XBox', 'Playstation'),( 1.544, 0.325, 0.653)),
  2022: (('Switch', 'XBox', 'Playstation'),( 1.328, 0.605, 0.708)),
  2025: (('Switch', 'XBox', 'Playstation'),( 1.140, 0.456, 1.257)),
}

plt.bar(console_sales[2025][0], console_sales[2025][1])

plt.bar(console_sales[2025][0], console_sales[2025][1], color=['red', 'blue', 'orange'])
plt.savefig('test.png')

import io

buffer = io.BytesIO()
plt.savefig(buffer, format='png')

image = Image.open(buffer)
image.show()

images = []
for year, data in console_sales.items():
  plt.bar(data[0], data[1], color=['red', 'blue', 'orange'])
  buffer = io.BytesIO()
  plt.savefig(buffer, format='png')
  image = Image.open(buffer)
  images.append(image)
images[0].save('animated_graph.gif', save_all=True, append_images=images[1:], duration=500, loop=0)