import subprocess as subp
from logging import exception
import os
from glob import glob


def mod_metadata(audio_path, cover_path, album, artist, title, output_path):
    cmd = [
        'ffmpeg',
        '-i', audio_path,
        '-i', cover_path,
        '-map', '0',
        '-map', '1',
        '-metadata', f'album={album}',
        '-metadata', f'artist={artist}',
        '-metadata', f'title={title}',
        '-c', 'copy',
        '-id3v2_version', '3',
        '-disposition:v:0', 'attached_pic',
        output_path,
        '-y'  # overwrite output
    ]
    subp.run(cmd, check=True)

def find_cover():
    if os.path.exists('cover.png'):
        return 'cover.png'
    elif os.path.exists('cover.jpg'):
        return 'cover.jpg'
    return None

def find_audio():
    audio_exts = ['.mp3', '.m4a', '.wav', '.flac']
    for ext in audio_exts:
        files = glob(f'*{ext}')
        if files:
            return files[0]
    return None


if __name__ == '__main__':

    print("""
███╗░░░███╗███████╗████████╗░█████╗░
████╗░████║██╔════╝╚══██╔══╝██╔══██╗
██╔████╔██║█████╗░░░░░██║░░░███████║
██║╚██╔╝██║██╔══╝░░░░░██║░░░██╔══██║
██║░╚═╝░██║███████╗░░░██║░░░██║░░██║
╚═╝░░░░░╚═╝╚══════╝░░░╚═╝░░░╚═╝░░╚═╝

███╗░░░███╗░█████╗░██████╗░
████╗░████║██╔══██╗██╔══██╗
██╔████╔██║██║░░██║██║░░██║
██║╚██╔╝██║██║░░██║██║░░██║
██║░╚═╝░██║╚█████╔╝██████╔╝
╚═╝░░░░░╚═╝░╚════╝░╚═════╝░

"Built for Navidrome, endless possibilities" """)
    while True:
            try:
                AUDIO_PATH = find_audio()
                if not AUDIO_PATH:
                    AUDIO_PATH = input('Audio file path\n>>>: ')
                OUTPUT_PATH = f'output_{AUDIO_PATH}'

                TITLE = input('Title\n>>>: ')
                ALBUM = input('Album\n>>>: ')
                ARTIST = input('Artist\n>>>: ')

                COVER_PATH = find_cover()
                if not COVER_PATH:
                    COVER_PATH = input('Cover image path\n>>>: ')

                mod_metadata(audio_path=AUDIO_PATH, cover_path=COVER_PATH, album=ALBUM, artist=ARTIST, title=TITLE, output_path=OUTPUT_PATH)
                subp.run(['rm', '-rf', AUDIO_PATH])

                DO_ANOTHER_FILE = input('Do another file? (y/n)\n>>>: ')
                if DO_ANOTHER_FILE.lower() != 'y':
                    break

            except exception as e:
                print('An Error Occurred:\n', e)
                break