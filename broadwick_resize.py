import ffmpeg 

def pad_video_top_left(
    
input_path,
 
output_path,

canvas_width=1920,
canvas_height=1080
 ):

 ffmpeg.input(input_path).filter('pad',w=canvas_width, h=canvas_height, x=0, y=0, color='black').output(output_path).run(overwrite_output=True)

 
 print (f"success, saved resized video to {output_path}")

pad_video_top_left(
    '/Users/jakekeating/Library/CloudStorage/OneDrive-FourGroup/Work FM/digital signage/able sign/AP/Broadwick screen/Resize_Me.mp4',
    '/Users/jakekeating/Library/CloudStorage/OneDrive-FourGroup/Work FM/digital signage/able sign/AP/Broadwick screen/Resized.mp4'
 )

