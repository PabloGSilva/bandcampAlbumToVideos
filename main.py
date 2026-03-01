import sys
from pathlib import Path
from moviepy import ImageClip, AudioFileClip, concatenate_audioclips


def clean_path(path_str):
    return Path(path_str.strip().strip('"').strip("'")).expanduser().resolve()


def format_timestamp(seconds):
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    return f"{hours:02}:{minutes:02}:{secs:02}"


def generate_individual_video(wav_file, cover_image):
    print(f"Generating video for: {wav_file.name}")

    audio = AudioFileClip(str(wav_file))
    image = ImageClip(str(cover_image)).with_duration(audio.duration)

    video = image.with_audio(audio)

    output_path = wav_file.with_suffix(".mp4")

    video.write_videofile(
        str(output_path),
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    print(f"✔ Created: {output_path.name}")


def generate_full_album(wav_files, cover_image, folder):
    print("Generating full album video...")

    audios = []
    total_time = 0
    timestamps = []

    for wav in wav_files:
        audio = AudioFileClip(str(wav))
        audios.append(audio)
        timestamps.append((format_timestamp(total_time), wav.stem))
        total_time += audio.duration

    final_audio = concatenate_audioclips(audios)

    image = ImageClip(str(cover_image)).with_duration(final_audio.duration)
    video = image.with_audio(final_audio)

    output_video = folder / "full_album.mp4"

    video.write_videofile(
        str(output_video),
        fps=24,
        codec="libx264",
        audio_codec="aac"
    )

    print("✔ Album video created")

    # Generate timestamps file
    with open(folder / "timestamps.txt", "w", encoding="utf-8") as f:
        for ts, name in timestamps:
            f.write(f"{ts} - {name}\n")

    print("✔ timestamps.txt generated")


def main():
    folder_input = input("Paste the album folder path: ")
    folder = clean_path(folder_input)

    if not folder.exists() or not folder.is_dir():
        print("❌ Invalid path.")
        sys.exit(1)

    cover_image = folder / "cover.jpg"

    if not cover_image.exists():
        print("❌ cover.jpg not found.")
        sys.exit(1)

    wav_files = sorted(folder.glob("*.wav"))

    if not wav_files:
        print("❌ No .wav files found.")
        sys.exit(1)

    print("\nChoose mode:")
    print("1 - One video per track")
    print("2 - Single full album video")

    choice = input("Enter 1 or 2: ")

    if choice == "1":
        for wav in wav_files:
            generate_individual_video(wav, cover_image)
    elif choice == "2":
        generate_full_album(wav_files, cover_image, folder)
    else:
        print("❌ Invalid option.")


if __name__ == "__main__":
    main()
