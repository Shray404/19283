import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
def generate_image_from_text(prompt):
    APi_URL="https://api-inference.  huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers"
    headers={"Authorization":f"Bearer{HF_API_KEY}"}
    payload={"inputs":prompt}
    response=requests.post(API_URL,headers=headers,json=payload)
    if response.status_code==200:
        Image=Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f"Request fao;ed with status code{response.status_code}{response.text}")
def pass_proccess_image(image):
    enhancer=ImageEnhance.Brightness(image)
    bright_image=enchancer.enhance(1.2)
    contrast_image=enhancer.enhance(1.3)
    soft_focus_image=contrast.imagefilter(ImageFilter.GaussianBlur(radius=2))
    return soft_focus_image
def main():
    print("Welcome to the post-processing magic workshop")
    print("This program generates a image from text and applies post processing effects ")
    print("Type 'exit' to quit")
    while True:
        user_input=input(Enter a description for the image)
        if user_input.lower()=='exit':

            print("goodbye!")
            break
    try:
        print("\nGenerating image.. ")
        image=generate_image_from_text(user_input)
        print("Applying post processing effects...\n")
        processed_image=post_proccess_image(image)
        processed.image.show()
        save_option=input("Do you want to save this image? yes/no").strip().lower()
        if save_option=='yes':
            file_name=input("Enter a name for the image file (without extension)").strip()
            processed_image.save(f"{file_name}.png")
            print(f"Image saved as {file_name}.png\n")
        print("-"*80:"\n")
    except Exception as e:
        print(f"An error occured: (e)\n")
        if __name__=="__main__":
            main()



