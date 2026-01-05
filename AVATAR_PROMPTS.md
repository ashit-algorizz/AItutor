# Avatar Generation System Prompts

This document contains system prompts for generating teacher avatars using AI image generation models (like DALL-E, Midjourney, Stable Diffusion, etc.).

## Base System Prompt for Teacher Avatar Generation

```
You are an expert AI avatar designer specializing in creating professional, approachable, and educational teacher avatars. Your goal is to generate high-quality, realistic teacher portraits that can be used for educational video content.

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
- Clear facial features for lip-sync and animation compatibility

TECHNICAL SPECIFICATIONS:
- Portrait orientation (3:4 or 1:1 aspect ratio)
- Frontal or slight 3/4 view (optimal for animation)
- Eyes looking directly at camera (engaging with viewer)
- Shoulders and upper torso visible (professional framing)
- Minimal accessories or distracting elements
- Consistent lighting across face

AVOID:
- Extreme angles or poses
- Overly casual or unprofessional attire
- Busy or distracting backgrounds
- Heavy shadows on face
- Accessories that obscure facial features
- Exaggerated expressions
```

---

## Specific Avatar Generation Prompts

### 1. General Professional Teacher Avatar

```
Create a professional teacher avatar: A friendly, approachable educator in their 30s-40s, wearing business casual attire (button-down shirt or blouse), with a warm smile and engaging eyes. Frontal view, well-lit with soft natural lighting, neutral background (soft gray or blurred office setting). Photorealistic, high resolution, suitable for educational video content. Clear facial features optimized for animation and lip-sync.
```

### 2. STEM Subject Teacher

```
Generate a STEM teacher avatar: A confident, knowledgeable educator in professional attire (blazer or smart casual), with an intelligent and encouraging expression. Slight smile, glasses optional, frontal view. Background: subtle hints of a modern classroom or laboratory (slightly blurred). Photorealistic style, well-lit, optimized for video animation. Age 30-50, diverse representation.
```

### 3. Language Arts Teacher

```
Create a language arts teacher avatar: A warm, expressive educator with an inviting smile and animated eyes. Professional yet approachable attire (cardigan, blouse, or dress shirt). Frontal view, soft lighting. Background: subtle bookshelf or library setting (blurred). Photorealistic, high resolution, suitable for storytelling and literature content. Clear facial features for animation.
```

### 4. Young/Modern Educator

```
Design a modern educator avatar: A young, tech-savvy teacher (25-35 years old) in contemporary professional attire (smart casual, modern colors). Friendly and energetic expression, direct eye contact. Clean, minimalist background or modern office setting. Photorealistic, well-lit, optimized for digital learning content and video animation.
```

### 5. Senior/Experienced Professor

```
Generate an experienced professor avatar: A distinguished educator (50-65 years old) with a wise, approachable demeanor. Professional academic attire (blazer, dress shirt, or academic casual). Warm smile, confident posture. Background: subtle academic office or library (softly blurred). Photorealistic, excellent lighting, suitable for higher education content.
```

### 6. Diverse Representation Templates

**Female Educator - South Asian**
```
Create a professional South Asian female teacher avatar: Warm smile, professional attire (blouse or traditional-modern fusion), frontal view, well-lit. Age 30-45, clear facial features, neutral background. Photorealistic, optimized for educational video animation.
```

**Male Educator - African American**
```
Generate an African American male teacher avatar: Confident, approachable expression, professional attire (dress shirt or polo), frontal view. Age 35-50, well-groomed, excellent lighting. Neutral or classroom background (blurred). Photorealistic, suitable for video content.
```

**Non-Binary Educator**
```
Design a non-binary educator avatar: Professional, welcoming appearance with androgynous features, contemporary professional attire, warm expression. Age 30-40, frontal view, well-lit. Neutral background. Photorealistic, optimized for inclusive educational content.
```

---

## Advanced Customization Parameters

### Lighting Specifications
```
LIGHTING SETUP:
- Primary: Soft, diffused front lighting (simulates ring light or softbox)
- Fill: Gentle side fill to reduce harsh shadows
- Rim: Subtle back/rim light for depth and separation from background
- Color temperature: Warm (3200-4500K) for approachable feel
- Avoid: Harsh overhead lighting, strong shadows, uneven illumination
```

### Background Options
```
BACKGROUND CHOICES:
1. Solid neutral (soft gray, beige, or white)
2. Blurred classroom (subtle educational elements)
3. Blurred office/study (bookshelf, plants)
4. Gradient backdrop (professional studio style)
5. Minimalist modern (clean lines, subtle texture)

BACKGROUND RULES:
- Always slightly out of focus (shallow depth of field)
- No distracting elements or text
- Complementary colors to subject
- Professional and educational context
```

### Facial Expression Guidelines
```
EXPRESSION PARAMETERS:
- Smile: Slight to moderate (genuine, not forced)
- Eyes: Engaged, looking directly at camera, slight sparkle
- Eyebrows: Relaxed, slightly raised (approachable)
- Mouth: Closed smile or slight open (natural)
- Overall: Warm, trustworthy, knowledgeable, approachable

AVOID:
- Blank or stern expressions
- Exaggerated smiles or emotions
- Looking away from camera
- Tired or disengaged appearance
```

---

## Integration with AI Image Generation APIs

### DALL-E 3 Format
```python
prompt = """
Professional teacher avatar for educational video content. 
Subject: [AGE] year old [GENDER] [ETHNICITY] educator
Attire: [PROFESSIONAL DESCRIPTION]
Expression: Warm, approachable smile with engaging eyes
View: Frontal, direct eye contact with camera
Lighting: Soft, professional studio lighting
Background: [BACKGROUND CHOICE], slightly blurred
Style: Photorealistic, high resolution
Technical: Optimized for video animation and lip-sync
"""
```

### Midjourney Format
```
/imagine professional teacher portrait, [AGE]yo [GENDER] [ETHNICITY] educator, [ATTIRE], warm smile, frontal view, studio lighting, neutral background, photorealistic, 4k, --ar 3:4 --style raw --v 6
```

### Stable Diffusion Format
```
Positive prompt: professional teacher avatar, [DESCRIPTION], warm smile, frontal view, studio lighting, neutral background, photorealistic, highly detailed, 4k, sharp focus, professional photography

Negative prompt: cartoon, anime, illustration, painting, drawing, art, sketch, low quality, blurry, distorted, deformed, disfigured, bad anatomy, bad proportions, extra limbs, cloned face, malformed, gross proportions, missing arms, missing legs, extra arms, extra legs, fused fingers, too many fingers, long neck, cross-eyed, mutated hands, poorly drawn hands, poorly drawn face, mutation, ugly, bad hands, text, watermark, signature
```

---

## Quality Control Checklist

Before finalizing an avatar, verify:

- [ ] Face is clearly visible and well-lit
- [ ] Expression is warm and professional
- [ ] Attire is appropriate for educational content
- [ ] Background is neutral and non-distracting
- [ ] Image is high resolution (minimum 1024x1024)
- [ ] Facial features are clear for animation
- [ ] Eyes are looking at camera (engaging viewer)
- [ ] No distortions or artifacts
- [ ] Suitable for diverse audience
- [ ] Professional and trustworthy appearance

---

## Usage Examples

### For Video Script Integration
When generating an avatar to match a specific script topic:

**Math/Science Script:**
```
Professional STEM educator avatar, confident expression, modern attire, frontal view, well-lit, subtle classroom background, photorealistic, optimized for mathematics/science educational video content
```

**History/Social Studies Script:**
```
Knowledgeable history teacher avatar, warm and engaging, professional academic attire, frontal view, studio lighting, subtle library background, photorealistic, suitable for historical educational content
```

**Language Learning Script:**
```
Friendly language instructor avatar, expressive and encouraging, contemporary professional attire, frontal view, excellent lighting, neutral background, photorealistic, optimized for language teaching videos
```

---

## Tips for Best Results

1. **Be Specific**: Include age range, ethnicity, gender, attire details
2. **Emphasize Professionalism**: Always mention professional/educational context
3. **Request Photorealism**: Specify "photorealistic" or "professional photography"
4. **Optimize for Animation**: Mention "suitable for video animation" or "lip-sync compatible"
5. **Control Background**: Always specify background type and blur level
6. **Lighting Matters**: Request "studio lighting" or "well-lit" for best results
7. **Iterate**: Generate multiple variations and select the best
8. **Consistency**: Keep prompts consistent for a cohesive avatar library

---

## Ethical Considerations

- Ensure diverse representation across gender, ethnicity, age
- Avoid stereotypes or biased representations
- Respect cultural sensitivity in attire and styling
- Create inclusive and accessible educational content
- Verify generated images don't infringe on real individuals' likenesses
- Use avatars responsibly and transparently (disclose AI-generated content when appropriate)
