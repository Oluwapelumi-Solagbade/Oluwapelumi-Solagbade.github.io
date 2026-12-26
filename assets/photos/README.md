Drop photos here as square-ish JPGs, max 1200x1200, under about 300 KB each.

Expected filenames (referenced from index.html):
  aaic.jpg  oxford.jpg  cambridge.jpg  japan.jpg  julich.jpg  hagerman.jpg

To resize and compress on the command line:
  magick input.jpg -resize 1200x1200^ -gravity center -extent 1200x1200 -quality 82 aaic.jpg

Then in build.py, find the matching block, delete the <div class="ph"> line and
uncomment the <img> above it.
