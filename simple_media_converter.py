"""
Simple MP4 to MP3 converter using moviepy.  For quick conversions.  Install with pip:
https://pypi.org/project/moviepy/

Usage:
# As a library
from simple_media_converter import convert_mp4_to_mp3
convert_mp4_to_mp3("my_video.mp4")# Quick conversion
convert_mp4_to_mp3("my_video.mp4", "my_audio.mp3", "192k")# Custom settings
# Command line
python simple_media_converter.py video.mp4
python simple_media_converter.py video.mp4 output.mp3 256k
"""

from moviepy.editor import VideoFileClip
from pathlib import Path


def convert_mp4_to_mp3(
    input_file: str,
    output_file: str = None,
    bitrate: str = "320k"
) -> str:
    """
    Convert MP4 video to MP3 audio.
    
    Args:
        input_file: Path to MP4 file
        output_file: Path for MP3 output (auto-generated if None)
        bitrate: Audio quality - "320k" (best), "256k", "192k", or "128k"
    
    Returns:
        Path to the created MP3 file
    
    Raises:
        FileNotFoundError: If input file doesn't exist
    
    Example:
        >>> convert_mp4_to_mp3("vacation.mp4")
        'vacation.mp3'
        
        >>> convert_mp4_to_mp3("video.mp4", "audio.mp3", "192k")
        'audio.mp3'
    """
    # Check file exists
    input_path = Path(input_file)
    if not input_path.exists():
        raise FileNotFoundError(f"File not found: {input_file}")
    
    # Auto-generate output name if needed
    if output_file is None:
        output_file = input_path.with_suffix('.mp3')
    
    # Load video and extract audio
    print(f"Loading: {input_file}")
    video = VideoFileClip(str(input_file))
    
    try:
        # Convert to MP3
        print(f"Converting at {bitrate}...")
        video.audio.write_audiofile(
            str(output_file),
            bitrate=bitrate,
            logger='bar'  # Show progress bar
        )
        
        print(f"✓ Created: {output_file}")
        return str(output_file)
        
    finally:
        # Always close to free memory
        video.close()


# Command line interface
if __name__ == "__main__":
    import sys
    
    # Show help if no arguments
    if len(sys.argv) < 2:
        print("MP4 to MP3 Converter")
        print("\nUsage:")
        print("  python simple_media_converter.py <input.mp4>")
        print("  python simple_media_converter.py <input.mp4> <output.mp3>")
        print("  python simple_media_converter.py <input.mp4> <output.mp3> <bitrate>")
        print("\nBitrate: 320k (default), 256k, 192k, 128k")
        print("\nExamples:")
        print("  python simple_media_converter.py video.mp4")
        print("  python simple_media_converter.py video.mp4 audio.mp3 192k")
        sys.exit(0)
    
    # Parse arguments
    input_file = sys.argv[1]
    output_file = sys.argv[2] if len(sys.argv) > 2 else None
    bitrate = sys.argv[3] if len(sys.argv) > 3 else "320k"
    
    # Convert
    try:
        convert_mp4_to_mp3(input_file, output_file, bitrate)
    except Exception as e:
        print(f"✗ Error: {e}")
        sys.exit(1)