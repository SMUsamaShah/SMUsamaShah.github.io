# Project thumbnails

Use a real screenshot or an existing image of the project's output. Do not add generic placeholder artwork or generate illustrations for catalogue cards. If there is no useful screenshot, leave the thumbnail out.

The catalogue loads only the local `.webp` files in this directory. Each is one static frame, 640 × 360 pixels and at most 100,000 bytes. Screenshots keep their proportions. Do not point cards at original screenshots or GIFs: CSS scaling does not reduce the download size.

## Add or replace a thumbnail

Capture the project's interface or choose a relevant existing image, then run this optional authoring helper with Python and Pillow:

```sh
python3 projects/thumbnails/make_thumbnail.py screenshot.png projects/thumbnails/project-name.webp
```

To extract a single frame from a GIF, add `--frame 30`. The helper strips animation and metadata, resizes the image and enforces the size limit. The website itself needs no build step or image processing dependencies.

Reference the result in the card:

```html
<div class="project-thumb">
  <img src="thumbnails/project-name.webp" alt="" width="640" height="360" loading="lazy" decoding="async">
</div>
```

Use an empty `alt` when the adjacent linked project title already identifies the image. Update `sources.json` with the original source or project URL and the new file size. Keep full-size originals out of this directory.

The 30 current thumbnails total 477,568 bytes. Artificial Life previously used the full 87,777,220-byte, 376-frame GIF at 1920 × 1080; its catalogue thumbnail is now a single 57,586-byte frame. The source animation remains in the project's repository.

Procedural Galaxy has no screenshot because the capture browser could not create a WebGL context. CHIP-8 has no screenshot because its repository bundles no ROM and the initial screen has no visual output. Their cards show the project title and details without a placeholder.
