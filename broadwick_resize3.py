import ffmpeg

#1 creating the function "resize_and_overlay"
def resize_and_overlay(input_path, output_path, canvas_w=1920, canvas_h=1080, vid_w=384, vid_h=672):
    #2 Probe input video duration
    probe = ffmpeg.probe(input_path)
    duration = float(probe['format']['duration'])

    #3 [BASE] Create black canvas source for background
    base = ffmpeg.input(
        f"color=black:size={canvas_w}x{canvas_h}:d={duration}", 
        f='lavfi', 
        t=duration
    )

    #4 [VIDEO] Input video and scale it to the "vid_w" and "vid_h" from part 1
    video = ffmpeg.input(input_path).filter('scale', vid_w, vid_h)

    #5 Overlay scaled video on black canvas
    out = ffmpeg.overlay(base, video, x=0, y=0)

    #6 Output the file
    ffmpeg.output(out, output_path).run(overwrite_output=True)

    print(f"Success! Video saved at: {output_path}")

#7 Run the function
resize_and_overlay(
    "/Users/jakekeating/Library/CloudStorage/OneDrive-FourGroup/Work FM/digital signage/able sign/AP/Broadwick screen/Resize_Me_Broadwick.mp4",
    "/Users/jakekeating/Library/CloudStorage/OneDrive-FourGroup/Work FM/digital signage/able sign/AP/Broadwick screen/Resized_Broadwick.mp4"
)
