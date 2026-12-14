"""Render one independent environment pass and retain its selected still."""
import subprocess
import imageio_ffmpeg
import cv2 as cv
from .orbit import OUT
from .spillway import render
if __name__=='__main__':
    args=[imageio_ffmpeg.get_ffmpeg_exe(),'-v','error','-n','-f','rawvideo','-pix_fmt','bgr24','-s','1920x1080','-r','24','-i','-','-preset','veryfast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',str(OUT/'S19_wind.mp4')]
    with subprocess.Popen(args,stdin=subprocess.PIPE) as enc:
        with enc.stdin:
            for f in range(320):
                im=render(f)
                if f==126:
                    cv.imwrite(str(OUT/'S19.png'),im)
                    cv.imwrite(str(OUT/'spillway.jpg'),cv.resize(im,(1024,576),interpolation=cv.INTER_AREA))
                enc.stdin.write(im.tobytes())
        raise SystemExit(enc.wait())

