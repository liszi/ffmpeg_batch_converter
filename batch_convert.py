import argparse
import os
from concurrent.futures import ThreadPoolExecutor

import ffmpeg


def compress(input_file, output_file):
    print(f'compressing video {input_file} to {output_file}')
    #ffmpeg.input(input_file).output(output_file, vcodec='libx265', format='mp4').run()
    ffmpeg.input(input_file).output(output_file, vcodec='libx265', format='mp4', crf=20).run()


def compress_to_same_folder(input_file):
    out_file_name = f'{os.path.splitext(os.path.basename(input_file))[0]}_compressed.mp4'
    out_file_path = os.path.join(os.path.dirname(input_file), out_file_name)
    compress(input_file, out_file_path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='FFMPEG based batch video compressor.')
    parser.add_argument('videos', metavar='VIDEOS', type=str, nargs='+', help='Video files to compress.')
    args = parser.parse_args()

    with ThreadPoolExecutor(max_workers=5) as executor:
        executor.map(compress_to_same_folder, args.videos)

