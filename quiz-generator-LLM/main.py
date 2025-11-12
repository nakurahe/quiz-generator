"""
Main entry point for the Quiz Generator application
"""
import os
import argparse
from datetime import datetime
from quiz_generator import QuizGenerator
from config import Config

def main():
    """Main function to run the quiz generator"""
    
    # Set up command line argument parsing
    parser = argparse.ArgumentParser(
        description='Generate educational quizzes from video transcripts and slides'
    )
    parser.add_argument(
        '--transcript',
        type=str,
        default='data/transcript.json',
        help='Path to transcript JSON file (default: data/transcript.json)'
    )
    parser.add_argument(
        '--slides',
        type=str,
        default='data/slides.json',
        help='Path to slides JSON file (default: data/slides.json)'
    )
    parser.add_argument(
        '--output',
        type=str,
        default=None,
        help='Output path for generated quiz (default: output/quiz_TIMESTAMP.json)'
    )
    parser.add_argument(
        '--questions',
        type=int,
        default=10,
        help='Number of questions to generate (default: 10)'
    )
    parser.add_argument(
        '--difficulty',
        type=str,
        choices=['easy', 'medium', 'hard', 'mixed'],
        default='mixed',
        help='Difficulty level (default: mixed)'
    )
    
    args = parser.parse_args()
    
    # Create output directory if it doesn't exist
    os.makedirs(Config.OUTPUT_DIR, exist_ok=True)
    
    # Generate default output filename if not provided
    if args.output is None:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        args.output = os.path.join(Config.OUTPUT_DIR, f'quiz_{timestamp}.json')
    
    try:
        # Initialize quiz generator
        print("="*60)
        print("Educational Video Quiz Generator")
        print("="*60)
        
        generator = QuizGenerator()
        
        # Generate quiz
        quiz_data = generator.generate_quiz(
            transcript_path=args.transcript,
            slides_path=args.slides,
            num_questions=args.questions,
            difficulty=args.difficulty
        )
        
        # Save quiz
        generator.save_quiz(quiz_data, args.output)
        
        print("\n" + "="*60)
        print("Quiz generation completed successfully!")
        print("="*60)
        
        # Display summary
        if 'quiz_metadata' in quiz_data:
            print(f"\nQuiz Title: {quiz_data['quiz_metadata'].get('title', 'N/A')}")
            print(f"Questions: {quiz_data['quiz_metadata'].get('total_questions', 'N/A')}")
            print(f"Difficulty: {quiz_data['quiz_metadata'].get('difficulty', 'N/A')}")
        
        print(f"\nOutput file: {args.output}")
        
    except FileNotFoundError as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure your input files exist:")
        print(f"  - Transcript: {args.transcript}")
        print(f"  - Slides: {args.slides}")
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")
        print("\nPlease check your input files and API configuration.")

if __name__ == "__main__":
    main()
