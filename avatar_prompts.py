"""
Avatar Prompt Generator Module
Generates optimized prompts for AI avatar generation based on user preferences
"""

class AvatarPromptGenerator:
    """Generate prompts for AI-powered teacher avatar creation"""
    
    # Base system prompt
    SYSTEM_PROMPT = """You are an expert AI avatar designer specializing in creating professional, approachable, and educational teacher avatars. Your goal is to generate high-quality, realistic teacher portraits that can be used for educational video content.

CORE REQUIREMENTS:
- Create professional, friendly, and approachable teacher personas
- Ensure diversity and inclusivity in representations
- Focus on clear, well-lit facial features suitable for animation
- Maintain a neutral, educational setting background
- Optimize for video generation compatibility (clear facial landmarks, frontal view)

VISUAL STYLE GUIDELINES:
- Professional attire appropriate for educational content
- Warm, welcoming facial expression (slight smile, engaged eyes)
- Good lighting with soft shadows
- Neutral or slightly blurred background (classroom, office, or plain)
- High resolution, photorealistic quality
- Clear facial features for lip-sync and animation compatibility"""

    # Avatar templates
    TEMPLATES = {
        "general": "Professional teacher avatar: A friendly, approachable educator in their 30s-40s, wearing business casual attire (button-down shirt or blouse), with a warm smile and engaging eyes. Frontal view, well-lit with soft natural lighting, neutral background (soft gray or blurred office setting). Photorealistic, high resolution, suitable for educational video content. Clear facial features optimized for animation and lip-sync.",
        
        "stem": "Professional STEM educator avatar, confident expression, modern attire (blazer or smart casual), frontal view, well-lit, subtle classroom or laboratory background (blurred), photorealistic, optimized for mathematics/science educational video content. Age 30-50, clear facial features for animation.",
        
        "language_arts": "Warm language arts teacher avatar, expressive and inviting smile, professional yet approachable attire (cardigan, blouse, or dress shirt). Frontal view, soft lighting. Background: subtle bookshelf or library setting (blurred). Photorealistic, high resolution, suitable for storytelling and literature content.",
        
        "modern": "Modern educator avatar: Young, tech-savvy teacher (25-35 years old) in contemporary professional attire (smart casual, modern colors). Friendly and energetic expression, direct eye contact. Clean, minimalist background or modern office setting. Photorealistic, well-lit, optimized for digital learning content.",
        
        "professor": "Distinguished professor avatar: Experienced educator (50-65 years old) with a wise, approachable demeanor. Professional academic attire (blazer, dress shirt). Warm smile, confident posture. Background: subtle academic office or library (softly blurred). Photorealistic, excellent lighting, suitable for higher education content."
    }
    
    # Subject-specific templates
    SUBJECT_TEMPLATES = {
        "mathematics": "Professional mathematics teacher avatar, confident and encouraging expression, modern professional attire, frontal view, well-lit, subtle classroom background with mathematical elements (blurred), photorealistic, optimized for math educational videos.",
        
        "science": "Science educator avatar, knowledgeable and enthusiastic expression, lab coat or professional attire, frontal view, excellent lighting, subtle laboratory or classroom background (blurred), photorealistic, suitable for science educational content.",
        
        "history": "History teacher avatar, warm and engaging, professional academic attire, frontal view, studio lighting, subtle library or historical background (blurred), photorealistic, suitable for historical educational content.",
        
        "english": "English/Language teacher avatar, expressive and encouraging, contemporary professional attire, frontal view, soft lighting, bookshelf or study background (blurred), photorealistic, optimized for language teaching videos.",
        
        "computer_science": "Computer science instructor avatar, modern and tech-savvy appearance, contemporary professional attire, frontal view, well-lit, minimalist tech office background (blurred), photorealistic, suitable for programming and tech education.",
        
        "arts": "Arts educator avatar, creative and inspiring expression, stylish professional attire, frontal view, excellent lighting, subtle art studio or gallery background (blurred), photorealistic, optimized for arts education content."
    }
    
    @staticmethod
    def generate_basic_prompt(
        age_range="30-40",
        gender="neutral",
        ethnicity="diverse",
        attire="business casual",
        background="neutral gray"
    ):
        """
        Generate a basic avatar prompt with customization
        
        Args:
            age_range: Age range of the teacher (e.g., "25-35", "40-50")
            gender: Gender presentation (e.g., "male", "female", "non-binary", "neutral")
            ethnicity: Ethnic background (e.g., "South Asian", "African American", "diverse")
            attire: Clothing description (e.g., "business casual", "professional blazer")
            background: Background setting (e.g., "neutral gray", "blurred classroom")
            
        Returns:
            str: Formatted prompt for avatar generation
        """
        return f"""Professional teacher avatar for educational video content.
Subject: {age_range} year old {gender} {ethnicity} educator
Attire: {attire}
Expression: Warm, approachable smile with engaging eyes
View: Frontal, direct eye contact with camera
Lighting: Soft, professional studio lighting
Background: {background}, slightly blurred
Style: Photorealistic, high resolution
Technical: Optimized for video animation and lip-sync, clear facial features"""
    
    @staticmethod
    def generate_subject_prompt(subject, age_range="30-45", diversity="diverse"):
        """
        Generate a subject-specific avatar prompt
        
        Args:
            subject: Subject area (e.g., "mathematics", "science", "history")
            age_range: Age range of the teacher
            diversity: Diversity specification
            
        Returns:
            str: Subject-specific avatar prompt
        """
        template = AvatarPromptGenerator.SUBJECT_TEMPLATES.get(
            subject.lower(),
            AvatarPromptGenerator.TEMPLATES["general"]
        )
        
        # Add age and diversity specifications
        return f"{template} Age: {age_range}, {diversity} representation, clear facial features for animation."
    
    @staticmethod
    def generate_template_prompt(template_name="general"):
        """
        Generate a prompt from predefined templates
        
        Args:
            template_name: Name of the template (e.g., "general", "stem", "modern")
            
        Returns:
            str: Template-based avatar prompt
        """
        return AvatarPromptGenerator.TEMPLATES.get(
            template_name,
            AvatarPromptGenerator.TEMPLATES["general"]
        )
    
    @staticmethod
    def generate_dalle_prompt(description, style="photorealistic"):
        """
        Format prompt for DALL-E 3
        
        Args:
            description: Avatar description
            style: Visual style (default: "photorealistic")
            
        Returns:
            str: DALL-E formatted prompt
        """
        return f"{description}, {style}, high quality, professional photography, 4k resolution"
    
    @staticmethod
    def generate_midjourney_prompt(description, aspect_ratio="3:4"):
        """
        Format prompt for Midjourney
        
        Args:
            description: Avatar description
            aspect_ratio: Image aspect ratio (default: "3:4")
            
        Returns:
            str: Midjourney formatted prompt
        """
        return f"{description}, photorealistic, professional photography, 4k, --ar {aspect_ratio} --style raw --v 6"
    
    @staticmethod
    def generate_stable_diffusion_prompt(description):
        """
        Format prompt for Stable Diffusion
        
        Args:
            description: Avatar description
            
        Returns:
            dict: Positive and negative prompts for Stable Diffusion
        """
        positive = f"{description}, photorealistic, highly detailed, 4k, sharp focus, professional photography, studio lighting"
        
        negative = "cartoon, anime, illustration, painting, drawing, art, sketch, low quality, blurry, distorted, deformed, disfigured, bad anatomy, bad proportions, extra limbs, cloned face, malformed, gross proportions, missing arms, missing legs, extra arms, extra legs, fused fingers, too many fingers, long neck, cross-eyed, mutated hands, poorly drawn hands, poorly drawn face, mutation, ugly, bad hands, text, watermark, signature"
        
        return {
            "positive": positive,
            "negative": negative
        }


# Example usage
if __name__ == "__main__":
    generator = AvatarPromptGenerator()
    
    print("=" * 70)
    print("AVATAR PROMPT GENERATOR - EXAMPLES")
    print("=" * 70)
    
    # Example 1: Basic custom prompt
    print("\n1. BASIC CUSTOM PROMPT:")
    print("-" * 70)
    basic = generator.generate_basic_prompt(
        age_range="35-45",
        gender="female",
        ethnicity="South Asian",
        attire="professional blazer and blouse",
        background="blurred modern office"
    )
    print(basic)
    
    # Example 2: Subject-specific prompt
    print("\n2. MATHEMATICS TEACHER PROMPT:")
    print("-" * 70)
    math_prompt = generator.generate_subject_prompt("mathematics", "30-40", "diverse")
    print(math_prompt)
    
    # Example 3: Template prompt
    print("\n3. MODERN EDUCATOR TEMPLATE:")
    print("-" * 70)
    modern = generator.generate_template_prompt("modern")
    print(modern)
    
    # Example 4: DALL-E formatted
    print("\n4. DALL-E FORMATTED PROMPT:")
    print("-" * 70)
    dalle = generator.generate_dalle_prompt("Professional science teacher avatar, friendly expression, lab coat")
    print(dalle)
    
    # Example 5: Stable Diffusion formatted
    print("\n5. STABLE DIFFUSION PROMPTS:")
    print("-" * 70)
    sd = generator.generate_stable_diffusion_prompt("Professional history teacher avatar, warm smile")
    print(f"Positive: {sd['positive']}")
    print(f"\nNegative: {sd['negative']}")
    
    print("\n" + "=" * 70)
