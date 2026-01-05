# Avatar Generation Quick Reference Guide

## Overview
This guide provides quick access to avatar generation prompts and the Python module for creating professional teacher avatars.

## Files Created
1. **AVATAR_PROMPTS.md** - Comprehensive prompt library with templates and guidelines
2. **avatar_prompts.py** - Python module for programmatic prompt generation

---

## Quick Start

### Option 1: Use Pre-made Templates (AVATAR_PROMPTS.md)

Copy and paste prompts directly from `AVATAR_PROMPTS.md` into your AI image generator:

**General Teacher:**
```
Professional teacher avatar: A friendly, approachable educator in their 30s-40s, wearing business casual attire (button-down shirt or blouse), with a warm smile and engaging eyes. Frontal view, well-lit with soft natural lighting, neutral background (soft gray or blurred office setting). Photorealistic, high resolution, suitable for educational video content.
```

**STEM Teacher:**
```
Professional STEM educator avatar, confident expression, modern attire (blazer or smart casual), frontal view, well-lit, subtle classroom or laboratory background (blurred), photorealistic, optimized for mathematics/science educational video content.
```

### Option 2: Use Python Module (avatar_prompts.py)

```python
from avatar_prompts import AvatarPromptGenerator

generator = AvatarPromptGenerator()

# Generate custom prompt
prompt = generator.generate_basic_prompt(
    age_range="30-40",
    gender="female",
    ethnicity="diverse",
    attire="professional blazer",
    background="blurred classroom"
)

# Generate subject-specific prompt
math_prompt = generator.generate_subject_prompt("mathematics", "35-45")

# Use template
modern_prompt = generator.generate_template_prompt("modern")

# Format for specific platform
dalle_prompt = generator.generate_dalle_prompt(prompt)
```

---

## Available Templates

### General Templates
- `general` - All-purpose professional teacher
- `stem` - Science/Technology/Engineering/Math educator
- `language_arts` - Language and literature teacher
- `modern` - Young, tech-savvy educator
- `professor` - Senior/experienced academic

### Subject-Specific Templates
- `mathematics` - Math teacher
- `science` - Science educator
- `history` - History/Social studies teacher
- `english` - Language/English teacher
- `computer_science` - CS/Programming instructor
- `arts` - Arts educator

---

## Platform-Specific Formatting

### DALL-E 3
```python
dalle_prompt = generator.generate_dalle_prompt(
    "Professional teacher avatar, warm smile, business casual"
)
# Output: "Professional teacher avatar, warm smile, business casual, photorealistic, high quality, professional photography, 4k resolution"
```

### Midjourney
```python
mj_prompt = generator.generate_midjourney_prompt(
    "Professional teacher avatar, warm smile",
    aspect_ratio="3:4"
)
# Output: "Professional teacher avatar, warm smile, photorealistic, professional photography, 4k, --ar 3:4 --style raw --v 6"
```

### Stable Diffusion
```python
sd_prompts = generator.generate_stable_diffusion_prompt(
    "Professional teacher avatar, warm smile"
)
print(sd_prompts['positive'])  # Positive prompt
print(sd_prompts['negative'])  # Negative prompt
```

---

## Customization Examples

### Example 1: Diverse Female Math Teacher
```python
prompt = generator.generate_basic_prompt(
    age_range="35-45",
    gender="female",
    ethnicity="South Asian",
    attire="professional blazer and blouse",
    background="blurred classroom with mathematical elements"
)
```

### Example 2: Young Male CS Instructor
```python
prompt = generator.generate_basic_prompt(
    age_range="28-35",
    gender="male",
    ethnicity="diverse",
    attire="smart casual, modern tech style",
    background="minimalist tech office"
)
```

### Example 3: Senior Professor
```python
prompt = generator.generate_template_prompt("professor")
```

---

## Best Practices

### ✅ DO:
- Specify age range (e.g., "30-40 years old")
- Include diversity specifications
- Request "photorealistic" style
- Mention "frontal view" for animation compatibility
- Specify "well-lit" or "studio lighting"
- Request "clear facial features"
- Include "suitable for video animation"

### ❌ DON'T:
- Use extreme angles or poses
- Request busy backgrounds
- Forget to specify professional attire
- Use vague descriptions
- Request cartoon or illustrated styles (unless intentional)

---

## Integration with Your App

### Current Implementation
The app currently allows users to upload images. To integrate AI generation:

1. **Add to UI** (in `app.py`):
```python
# In the Avatar Creator tab
with st.expander("🎨 Generate Avatar with AI"):
    subject = st.selectbox("Subject Area", 
        ["General", "Mathematics", "Science", "History", "English", "Computer Science"])
    
    age_range = st.slider("Age Range", 25, 65, (30, 45))
    
    if st.button("Generate Prompt"):
        from avatar_prompts import AvatarPromptGenerator
        generator = AvatarPromptGenerator()
        
        prompt = generator.generate_subject_prompt(
            subject.lower(),
            f"{age_range[0]}-{age_range[1]}"
        )
        
        st.text_area("Copy this prompt to your AI image generator:", prompt, height=200)
        st.info("Use this prompt with DALL-E, Midjourney, or Stable Diffusion")
```

2. **Future Enhancement**: Integrate with DALL-E API directly
```python
# Add to config.py
OPENAI_API_KEY  # Already exists for GPT

# Add to avatar generation
from openai import OpenAI
client = OpenAI(api_key=get_openai_api_key())

response = client.images.generate(
    model="dall-e-3",
    prompt=generated_prompt,
    size="1024x1024",
    quality="standard",
    n=1,
)

image_url = response.data[0].url
```

---

## Testing the Module

Run the example script:
```bash
python avatar_prompts.py
```

This will display examples of all prompt types.

---

## Tips for Best Results

1. **Iterate**: Generate multiple variations and select the best
2. **Be Specific**: More details = better results
3. **Test Different Platforms**: Each AI has strengths
4. **Save Successful Prompts**: Build your own library
5. **Maintain Consistency**: Use similar prompts for a cohesive avatar set

---

## Troubleshooting

**Problem**: Avatar looks too casual
- **Solution**: Emphasize "professional attire" and "business casual"

**Problem**: Background is distracting
- **Solution**: Add "blurred background" or "neutral background"

**Problem**: Face not suitable for animation
- **Solution**: Add "frontal view, clear facial features, optimized for animation"

**Problem**: Unrealistic or distorted features
- **Solution**: Emphasize "photorealistic, professional photography"

---

## Resources

- **Full Documentation**: See `AVATAR_PROMPTS.md`
- **Python Module**: See `avatar_prompts.py`
- **AI Platforms**:
  - DALL-E: https://platform.openai.com/docs/guides/images
  - Midjourney: https://docs.midjourney.com/
  - Stable Diffusion: https://stability.ai/

---

## Next Steps

1. Review `AVATAR_PROMPTS.md` for comprehensive templates
2. Test `avatar_prompts.py` with different parameters
3. Generate avatars using your preferred AI platform
4. Upload generated avatars to the app
5. Use with generated scripts for complete video content
