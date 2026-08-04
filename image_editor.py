"""
BSS Professional Image Editor ... a comprehensive tool for image batch processing.
This script provides various image editing capabilities with user friendly interphase 
"""

# libraries
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw, ImageFont
import os
import argparse
import sys 
from datetime import datetime
import random

class ProfessionalImageEditor:
    """
     Editor class to provide various image manipulation features
     Class is to handle everything from basic adjustments to advanced effects
    """
    
    def __init__(self, input_path='./images', output_path='./editedImages'):
        """
        Initiate the image editor with input and output paths
        
        Args:
            input_path (str): Directory contains images to edit
            output_path (str): Directory contains saved edited images
        """
        
        # creating instance vars
        self.input_path = input_path
        self.output_path = output_path
        
        # creating output directory if it dne
        # os.makedir()...for creating necessary parent directory
        if not os.path.exists(output_path):
            os.makedirs(output_path)
            print(f"Created output directory: {output_path}")
            

        # supported image formats for processing
        self.supported_formats = ('.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp')
        
        
        # log file for tracking operations performed
        self.log_file = os.path.join(output_path, 'editing_log.txt')
        
        
        # inititalise log file
        with open(self.log_file, 'w') as log:
            log.write(f"xxx BSS Image Editor log - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} xxx\n")

    
    def log_operation(self, message):
        """
        Log operations to a file for tracking and debugging

        Args:
            message(str) : operation description to log
        """   
        
        with open(self.log_file, 'a') as log:
            log.write(f"{datetime.now().strftime('%H:%M:%S')} - {message}\n")
        
    
    def open_image(self, filepath):
        """
        Safely open an image file with error handling
        
        Args:
            filepath(str): path to file image
            
        Returns: PIL image object or None if error 
        """
        try:
            img = Image.open(filepath)
            self.log_operation(f"Opened image: {os.path.basename(filepath)}")
            return img
        except Exception as e:
            print(f"Error opening {filepath}: {e}")
            return None
        
    
    def resize_image(self, img, width=None, height=None, maintain_aspect=True):
        """
        Resize image while optionally maintaining aspect ratio
        
        Args:
            img(Image): PIL image obj
            width(int): desired width in pixels
            height(int): desired height in pixels
            maintain_aspect(bool): whether to maintain aspect ratio
            
        Return:
            Image: resized image
        """
        
        # get original dimensions
        original_width, original_height = img.size
        
        # if both dimensions are None, return original image
        if width is None and height is None:
            return img
        
        
        # calc new dimensions
        if maintain_aspect:
            # cal asp ratio
            aspect_ratio = original_width / original_height
            
            if width is not None and height is None:
                # only width ...calc height to maintain asp ratio
                height = int(width / aspect_ratio)
            elif height is not None and width is None:
                #only heigh ... calc width wrt asp ratio
                width = int(height * aspect_ratio)
            elif width is not None and height is not None:
                # both specified/available ...check which is more constraining
                if width / height > aspect_ratio:
                    #width too large for the given height
                    width = int(height * aspect_ratio)
                else:
                    # height is too large for the given with
                    height = int(width / aspect_ratio)
                    
        else:
            # if not maintaining asp ratio ...use specified dimensions / original
            if width is None:
                width = original_width
            if height is None:
                height = original_height
                
        
        # resize the img using high-quality resampling
        resized_img = img.resize((width, height), Image.Resampling.LANCZOS)
        self.log_operation(f"Resized image to {width} x {height} (aspect maintained: {maintain_aspect})")
        return resized_img
    
    
    def apply_filter(self, img, filter_type, **kwargs):
        """
        Apply available filters to image
        
        Args:
            img(Image): PIL Img obj
            filter_type(str): type of filter to apply
            **kwargs: additional params for specific filters
            
        Returns:
            Image: Filtered image
        """
        filters ={
            'blur': ImageFilter.BLUR,
            'contour': ImageFilter.CONTOUR,
            'detail': ImageFilter.DETAIL,
            'edge_enhance': ImageFilter.EDGE_ENHANCE,
            'edge_enhance_more': ImageFilter.EDGE_ENHANCE_MORE,
            'emboss': ImageFilter.EMBOSS,
            'find_edges': ImageFilter.FIND_EDGES,
            'sharpen': ImageFilter.SHARPEN,
            'smooth': ImageFilter.SMOOTH,
            'smooth_more': ImageFilter.SMOOTH_MORE,
            'gaussian_blur': ImageFilter.GaussianBlur,
            'box_blur': ImageFilter.BoxBlur,
            'unsharp_mask': ImageFilter.UnsharpMask
        }
        
        try:
            if filter_type in filters:
                filter_obj = filters[filter_type]
                
                # handle filters that require params
                if filter_type in ['gausian_blur', 'box_blur']:
                    radius = kwargs.get('radius', 2)
                    filtered_img = img.filter(filter_obj(radius=radius))
                elif filter_type == 'unsharp_mask':
                    radius = kwargs.get('radius', 2)
                    percent = kwargs.get('percent', 150)
                    threshold = kwargs.get('threshold', 3)
                    filtered_img = img.filter(filter_obj(radius=radius, percent=percent, threshold=threshold))
                else:
                    # simple filters without parameters
                    filtered_img = img.filter(filter_obj)
                    
                self.log_operation(f"Applied {filter_type} filter")
                return filtered_img
            else:
                self.log_operation(f"Unknown filter type: {filter_type}")
                return img
        except Exception as e:
            print(f"Error applying filter {filter_type}: {e}")
            self.log_operation(f"ERROR applying filter {filter_type}: {e}")
            return img        
                    
      
    def adjust_brightness(self, img, factor):
        """
        Adjust Img brightness
        
        Args:
            img(Image): PIL Img obj
            factor(float): Contrast factor(>1 increases, <1 decreases)
            
        Returns:
            Img: contrast-adjusted img
        """
        enhancer = ImageEnhance.Contrast(img)
        adjusted_img = enhancer.enhance(factor)
        self.log_operation(f"Adjusted contrast by factor: {factor}")
        return adjusted_img
    
    def adjust_contrast(self, img, factor):
        """
        Adjust image contrast
        
        Args:
            img(Image): PIL Image object
            factor(float): Contrast factor (>1 increases, <1 decreases)
            
        Returns:
            Image: Contrast-adjusted image
        """
        enhancer = ImageEnhance.Contrast(img)
        adjusted_img = enhancer.enhance(factor)
        self.log_operation(f"Adjusted contrast by factor: {factor}")
        return adjusted_img
    
    
    def adjust_color(self, img, factor):
        """
        Adjust image colour saturation
        
        Args:
            img(Image): PIL image obj
            factor(float): Contrast factor(>1 increases saturation, <1 decreases)
        
        Return:
            Img: colour-adjusted image
        """
        enhancer = ImageEnhance.Color(img)
        adjusted_img = enhancer.enhance(factor)
        self.log_operation(f"Adjusted colour saturation by factor: {factor}")
        return adjusted_img        
        
          
    def adjust_sharpness(self, img, factor):
        """
        Adjust img sharpness
        
        Args:
            img(Image): PIL Img obj
            factor(float):Sharpness  factor(>1 increases, <1 decreases)
            
        Retruns:
            Image: Sharpness-adjusted image
        """
        enhancer = ImageEnhance.Sharpness(img)
        adjusted_img = enhancer.enhance(factor)
        self.log_operation(f"Adjusted sharpness by factor: {factor}")        
        return adjusted_img
    
    
    def rotate_image(self, img, angle):
        """
        Rotate image by specified angle/rotation
        
        Args:
            img(Image): PIL image obj
            angle(float): rotation angle in degrees
        
        Returns:
            Image: rotated image
        """
        rotated_img = img.rotate(angle, expand=True)
        self.log_operation(f"Rotated image by {angle} degrees")
        return rotated_img
    
    
    def flip_image(self, img, direction='horizontal'):
        """
        Flip image horizontally or vertically 
        
        Args:
            img(Image): PIL img obj
            direction(dir): 'horizontal' or 'vertical'
            
        Retruns:
            Image: flipped image
        """
        if direction.lower() == 'horizontal':
            flipped_img = img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
            self.log_operation("Flipped image horizontally")
        elif direction.lower() == 'vertical':
            flipped_img = img.transpose(Image.Transpose.FLIP_TOP_BOTTOM)
            self.log_operation("Flipped image vertically")
        else:
            self.log_operation(f"Unknown flip direction: {direction}")
            return img
        
        return flipped_img
    
    
    def convert_to_grayscale(self, img):
        """
        convert image to greyscale
        
        Args:
            img(Image): PIL image obj
            
        Returns:
            Image: Grayscale image
        """
        grayscale_img = img.convert('L')
        self.log_operation(f"Image converted to Grayscale")
        return grayscale_img
    
    
    def convert_to_sepia(self, img):
        """
        convert image to sepia
                
        Args:
            img(Image): PIL image obj
                    
        Returns:
            Image: Sepia-toned image
        """
        # convert first to grayscale
        grayscale_img = img.convert('L')
        
        # create new image for sepia
        sepia_img = Image.new('RGB', grayscale_img.size)

        # get pixels data
        pixels = sepia_img.load()
        
        #apply sepia transformation
        for i in range(grayscale_img.width):
            for j in range(grayscale_img.height):
                # get grayscale val
                gray = grayscale_img.getpixel((i,j))
                
                # apply sepia formulae
                red = min(255, int(gray * 1.1)) # warm tone
                green = min(255, int(gray * 0.9)) # slightly dimmer
                blue = min(255, int(gray * 0.7)) # remove cold tone
                
                # set pixel
                pixels[i, j] = (red, green, blue)
        
        self.log_operation("Image converted to Sepia tone")  
        return sepia_img 
    
    
    def crop_image(self, img, left, top, right, bottom):
        """
        Crop image to specified or desired shape/rectangle
        
        Args:
            img(Image):PIL img object
            left(int): Left coordinate
            top(int): Top coord.
            right(int): Right coord.
            bottom(int): Bottom coord
        
        Returns:
            Image: Cropped image       
        """
        cropped_img = img.crop((left, top, right, bottom))
        self.log_operation(f"Cropped image to: ({left}, {top}, {right}, {bottom})")
        return cropped_img
    
    
    def add_watermark(self, img, text='© BSS Photos 2026', position='bottom-right'):
        """
        Add text watermark to image
        
        Args:
            img(Image): PIL Img obj
            text(str): Watermark text
            position(str): Position on image
            
        Returns:
            Image: Image with watermark           
        """
        # create copy of image to work with
        watermarked_img = img.copy()
        
        # create drawing context
        draw = ImageDraw.Draw(watermarked_img)
        
        # create img dimensions
        width, height = watermarked_img.size 
        
        # try to load font...fall back to default if not available
        try:
            # try to use larger font size
            font_size = min(width, height) // 20
            font = ImageFont.truetype("arial.ttf", font_size)
        except:
            # fall back to default font
            font = ImageFont.load_default()
            
        # calc text position
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        # position mapping
        positions = {
            'top-left': (10, 10),
            'top-right': (width - text_width - 10, 10),
            'bottom-left': (10, height - text_height - 10),
            'bottom-right': (width - text_width - 10, height - text_height -10),
            'center': ((width - text_width) // 2, (height - text_height) // 2),
        }
        
        # calc position coordinates
        x, y = positions.get(position, positions['bottom-right'])
        
        # add semi-transparent background to make text readable
        # create shadow effect
        draw.text((x+2, y+2), text, font=font, fill=(0, 0, 0, 128))
        draw.text((x, y), text, font=font, fill=(255, 255, 255, 255))
        
        self.log_operation(f"Added watermark: '{text}' at {position}")
        return watermarked_img
    
    
    def apply_custom_batch_operations(self, img, operations):
        """
        Apply sequence of operations to an image
        
        Args:
            img(Image): PIL Image obj
            operations(list): list operation dictionaries
            
        Returns:
            Image: processed image 
        """
        # work on copy of the image to preserve original
        processed_img = img.copy()
        
        for op in operations:
            op_type = op.get('type')
            params = op.get('params', {})
            
            if op_type == 'resize':
                processed_img = self.resize_image(processed_img, **params)
            elif op_type == 'filter':
                processed_img = self.apply_filter(processed_img, **params)
            elif op_type == 'brightness':
                processed_img = self.adjust_brightness(processed_img, params.get('factor', 1.0))
            elif op_type == 'contrast':
                processed_img = self.adjust_contrast(processed_img, params.get('factor', 1.0))
            elif op_type == 'color':
                processed_img = self.adjust_color(processed_img, params.get('factor', 1.0))
            elif op_type == 'sharpness':
                processed_img = self.adjust_sharpness(processed_img, params.get('factor', 1.0))
            elif op_type == 'rotate':
                processed_img = self.rotate_image(processed_img, params.get('angle', 0))
            elif op_type == 'flip':
                processed_img = self.flip_image(processed_img, params.get('direction', 'horizontal'))
            elif op_type == 'grayscale':
                processed_img = self.convert_to_grayscale(processed_img)  
            elif op_type == 'sepia':
                processed_img = self.convert_to_sepia(processed_img) 
            elif op_type =='crop':
                processed_img = self.crop_image(processed_img, **params)
            elif op_type =='watermark':
                processed_img = self.add_watermark(processed_img, **params) 
            else:
                self.log_operation(f"Unknown operation type: {op_type}")
    
        return processed_img
    
    def process_single_image(self, filename, operations, output_suffix='_edited'):
        """
        Process single image with specified operations
        
        Args:
            filename(str): name of image file
            operations(list): list of operations to apply
            ouput_suffix(str): suffix to add to output filename
            
        Returns:
            bool: True if successful...False otherwise 
        """
        # get full file path
        file_path = os.path.join(self.input_path, filename)
        
        #check if file exists and supported
        if not os.path.exists(file_path):
            print(f"File not found: {file_path}")
            return False
        
        # check if file format is supported
        if not filename.lower().endswith(self.supported_formats):
            print(f"Unsupported file: {filename}")
            return False
        
        # open image
        img = self.open_image(file_path)
        if img is None:
            return False
        
        try:
            # apply opreations
            processed_img = self.apply_custom_batch_operations(img, operations)
                
            # generate output filename
            clean_name = os.path.splitext(filename)[0]
            output_filename = f"{clean_name}{output_suffix}.jpg"
            output_path = os.path.join(self.output_path, output_filename)
            
            # save processed image
            processed_img.save(output_path, 'JPEG', quality=95)
            
            self.log_operation(f"Saved edited image: {output_filename}")
            print(f"Processed: {filename} → {output_filename}")
            return True
        
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            self.log_operation(f"ERROR processing {filename}: {e}")
            return False
        
        
    
    def batch_process(self, operations, output_suffix='_edited', limit=None):
        """
        Process all images in input directory
        
        Args:
            operations(list): list of operations to apply 
            output_suffix(str): suffix to add to output filename
            limit(int): Max number of images to process
            
        Return:
            tuple: (processed_count, failed_count)
        """
        print("\nStarting batch processing...")
        print(f"Input directory: {self.input_path}")
        print(f"Ouput directory: {self.output_path}")
        print(f"Operations to apply: {len(operations)}")
        
        # get list of image files
        image_files = []
        for file in os.listdir(self.input_path):
            if file.lower().endswith(self.supported_formats):
                image_files.append(file)
                
        
        total_files = len(image_files)
        if limit:
            total_files = min(total_files, limit)   
            
        print(f"Found {len(image_files)} images, processing {total_files}")
        
        processed_count = 0
        failed_count = 0
        
        # processed each image
        for i, filename in enumerate(image_files[:total_files], 1):
            print(f"\n[{i}/{total_files}] Processing: {filename}")
            
            success = self.process_single_image(filename, operations, output_suffix)
            
            if success:
                processed_count += 1
            else:
                failed_count += 1   
                
        print(f"\nBatch processing completed!")
        print(f"Successfully processed: {processed_count}")
        print(f"Failed: {failed_count}")
        print(f"Log file saved: {self.log_file}") 
        
    
    def create_example_operations(self):
        """
        create set of example operations for demonstration
        
        Returns:
            list: list of operation dictionaries 
        """
        return [
            # {'type': 'resize', 'params': {'width': 800, 'maintain_aspect': True}},
            {'type': 'filter', 'params': {'filter_type': 'sharpen'}},
            {'type': 'brightness', 'params': {'factor': 1.1}},
            {'type': 'contrast', 'params': {'factor': 1.2}},
            {'type': 'rotate', 'params': {'angle': -90}},
            {'type': 'watermark', 'params': {'text': '© BSS Photos 2026'}}
            
        ]
        
    def interactive_mode(self):
        """
        Run editor in interactive mode with user promplts
        """
        print("\nxxx BSS Professional Image Editor --- Interactive Mode xxx")
        print("This mode is a guide through editing an image.")
        
        #Get input file
        while True:
          filename = input("\nEnter image filename (or 'Quit' to exit): ").strip()
          if filename.lower() == 'quit':
              return
          
          filepath = os.path.join(self.input_path, filename)
          if os.path.exists(filepath) and filename.lower().endswith(self.supported_formats):
              break
          print(f"File not found or unsupported format. Please try again.")
          
        # build operations list based on user input
        operations = []
        
        print("\nSelect operations to apply ...Enter a number:")
        print("1. Resize")
        print("2. Filter")
        print("3. Brightness")
        print("4. Contrast")
        print("5. Color/Saturation")
        print("6. Sharpness")
        print("7. Rotate")
        print("8. Flip")
        print("9. Grayside")
        print("10. Sepia")
        print("11. Crop")
        print("12. Add Watermark")
        print("13. Apply all default opreations")
        print("14. Done --- process image")
        
        while True:
            choice = input("\nChoice: ").strip()
            
            if choice == '1':
                width = input("Width in pixels, press Enter for auto")
                height = input("Height in pixels, press Enter for auto")
                params = {}
                if width:
                    params['width'] = int(width)
                if height:
                    params['height'] = int(height)
                params['maintain_aspect'] = input("Keep aspect ration? (Y/N): ").lower() != 'n'
                operations.append({'type': 'resize', 'params': params})
                
            elif choice == '2':
                filter_type = input("Filter type ...blur, sharpen, emboss etc.")
                operations.append({'type': 'filter', 'params': {'filter_type': filter_type}})
                
            elif choice == '3':
                factor = float(input("Brightness factor (0.5-2.0)"))
                operations.append({'type': 'brightness', 'params': {'factor': factor}})    
                
            elif choice == '4':
                factor = float(input("Contrast factor (0.5-2.0)"))
                operations.append({'type': 'contrast', 'params': {'factor': factor}})
                
            elif choice == '5':
                factor = float(input("Colour saturation factor (0.5-2.0)"))
                operations.append({'type': 'color', 'params': {'factor': factor}})           
        
            elif choice == '6':
                factor = float(input("Sharpness factor (0.5-2.0)"))
                operations.append({'type': 'sharpness', 'params': {'factor': factor}})
                
            elif choice == '7':
                angle = float(input("Rotation angle (degrees)"))
                operations.append({'type': 'rotate', 'params': {'angle': angle}})

            elif choice == '8':
                direction = float(input("Flip direction (horizontal/vertical)"))
                operations.append({'type': 'flip', 'params': {'direction': direction}})

            elif choice == '9':
                operations.append({'type': 'grayscale'})
                
            elif choice == '10':
                operations.append({'type': 'sepia'})
            
            elif choice == '11':
                print("Crop coordinates ...Pixels from top-left")
                left = int(input("Left: "))
                top = int(input("Top: "))
                right = int(input("Right: "))
                bottom = int(input("Bottom: "))
                operations.append({'type': 'crop', 'params': {'left': left, 'top': top, 'right': right, 'bottom': bottom}})

            elif choice == '12':
                text = input("Watermark text: ") or "BSS © 2026"
                position = input("Position ... bottom-right, top-left, center...etc") or 'bottom-right'
                operations.append({'type': 'watermark', 'params': {'text': text, 'position': position}})
                
            elif choice == '13':
                # use default set of operations
                operations = self.create_example_operations()
                print("Applied default operations set.")
                break
            
            elif choice == '14':
                break
            
            print(f"Operation added. Total operations: {len(operations)}")
            continue_choice = input("Add another opreation? (y/n): ")
            if continue_choice.lower() != 'y':
                break
            
        if operations:
            print(f"\nProcessing with {len(operations)} operations...")
            self.process_single_image(filename, operations, '_interactive')
        else:
            print("No operations selected. Exiting...")
            
    
def main():
    """
    Main fxn to run image editor with CL arguments
    """ 
    
    # set up a CL argument parser
    parser = argparse.ArgumentParser(
        description='BSS Professional Image Editor --- Batch Processing and Editing Tool',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    # define CL args
    parser.add_argument('-i', '--input',
                        default='./images',
                        help='Input directory path ...(default: ./images)')
                        
    parser.add_argument('-o', '--output',
                        default='./editedImages',
                        help='Output directory path ...(default: ./editedImages)')
    
    parser.add_argument('-s', '--suffix',
                        default='_edited',
                        help='Suffix for output ...(default: _edited)')
    
    parser.add_argument('-l', '--limit',
                        type=int,
                        help='Limit number of images to process')
    
    parser.add_argument('-m', '--mode',
                        choices=['batch', 'interactive', 'auto'],
                        default='batch',
                        help='Processing mode: batch, interactive, or auto')
    
    parser.add_argument('--resize',
                        nargs='*',
                        help='Resize width height [aspect]')
    
    parser.add_argument('--filter',
                        help='Apply filter: blur, sharpen, emboss, etc')
    
    parser.add_argument('--brightness',
                        type=float,
                        help='Adjust brightness factor (0.5-2.0)')
    
    parser.add_argument('--contrast',
                        type=float,
                        help='Adjust contrast factor (0.5-2.0)')
    
    parser.add_argument('--color',
                        type=float,
                        help='Adjust colour saturation (0.5-2.0)')
    
    parser.add_argument('--sharpness',
                        type=float,
                        help='Adjust sharpness factor (0.5-2.0)')
    
    parser.add_argument('--rotate',
                        type=float,
                        help='Rotate image by degrees')
    
    parser.add_argument('--flip',
                        choices=['horizontal', 'vertical'],
                        help='Flip direction')
    
    parser.add_argument('--grayscale',
                        action='store_true',
                        help='Convert to grayscale')
    
    parser.add_argument('--sepia',
                        action='store_true',
                        help='Convert to sepia')
    
    parser.add_argument('--watermark',
                        help='Add watermark text')
    
    parser.add_argument('--watermark-position',
                        default='bottom-right',
                        help='Watermark position')
    
    # parse CL args
    args = parser.parse_args()
    
    # create editor instance
    editor = ProfessionalImageEditor(args.input, args.output)
    
    # handle different modes
    if args.mode == 'interactive':
        editor.interactive_mode()
        return
    
    # build operations list from CL args
    operations = []
    
    if args.resize:
        try:
            params = {}
            if len(args.resize) >= 1:
                params['width'] = int(args.resize[0])
            if len(args.resize) >= 2:
                params['height'] = int(args.resize[1])
            if len(args.resize) >= 3:
                params['maintain_aspect'] = args.resize[2].lower() != 'false'
            operations.append({'type': 'resize', 'params': params})
        except ValueError:
            print("Invalid resize parameters. Using the defaults.")
            
    if args.filter:
        operations.append({'type': 'filter', 'params': {'filter_type': args.filter}})
        
    if args.brightness is not None:
        operations.append({'type': 'brightness', 'params': {'factor': args.brightness}})
    
    if args.contrast is not None:
        operations.append({'type': 'contrast', 'params': {'factor': args.contrast}})
    
    if args.color is not None:
        operations.append({'type': 'color', 'params': {'factor': args.color}})
                                    
    if args.sharpness is not None:
        operations.append({'type': 'sharpness', 'params': {'factor': args.sharpness}})
    
    if args.rotate is not None:
        operations.append({'type': 'rotate', 'params': {'angle': args.rotate}})
            
    if args.flip:
        operations.append({'type': 'flip', 'params': {'direction': args.flip}})
        
    if args.grayscale:
        operations.append({'type': 'grayscale'})
        
    if args.sepia:
        operations.append({'type': 'sepia'})
        
    if args.watermark:
        operations.append({'type': 'watermark',
                            'params': {'text': args.watermark,
                                        'position': args.watermark_position}})
        
    # if no operation specified ...use defaults set
    if not operations and args.mode != 'interactive':
        print("No operations specified. Using default operations.")
        operations = editor.create_example_operations()
        
    # process images
    if args.mode == 'auto':
        # process single image iff file exists
        auto_file = 'image_sample.jpg'
        if os.path.exists(os.path.join(args.input, auto_file)):
            editor.process_single_image(auto_file, operations, args.suffix)
        else:
            print(f"Auto mode requires a sample.jpg file in {args.input}")
    else:
        #batch processing
        editor.batch_process(operations, args.suffix, args.limit)
        
# entry point of script 
if __name__ == "__main__":      
    main()  
        
            
            
                
                        
        
                
                
                
        
                
                
                
                
                            
                            
                
                
            
            
            
            
            
    

        
        
                
            
        
        
        
            
        
        
        
            
            

                
                
        
        
        
        
    
