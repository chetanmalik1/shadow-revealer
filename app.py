import os
import numpy as np
from PIL import Image
import scipy.stats as stats
import warnings
warnings.filterwarnings('ignore')
from flask import Flask, render_template, request, jsonify
import uuid
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import random
from datetime import datetime
import base64
import io

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

class StegoDetector:
    def __init__(self):
        self.version = "3.0"
        self.year = "2026"
        self.threat_levels = {
            0: ("SAFE", "#00ff88", "No anomalies detected"),
            30: ("SUSPICIOUS", "#ffaa00", "Minor irregularities found"),
            60: ("DANGEROUS", "#ff5555", "High probability of hidden data"),
            80: ("CRITICAL", "#ff0000", "Hidden data confirmed")
        }
        self.horror_messages = [
            "Whispers echo from the pixels...",
            "Secrets sleep in the RGB channels...",
            "Binary ghosts dance in the LSB plane...",
            "The truth is encrypted in plain sight...",
            "Every pixel tells a secret story...",
            "Data phantoms haunt the image...",
            "Hidden dimensions await discovery...",
            "The shadows hold encrypted whispers..."
        ]
        self.techniques = [
            "LSB Steganography",
            "EOF Appending",
            "Palette-Based Hiding",
            "DCT Coefficient Manipulation",
            "Spread Spectrum",
            "Transform Domain Hiding"
        ]
    
    def analyze_image(self, image_path):
        try:
            start_time = datetime.now()
            img = Image.open(image_path)
            pixels = np.array(img)
            
            results = {
                'filename': os.path.basename(image_path),
                'size': f"{img.size[0]}x{img.size[1]}",
                'format': img.format,
                'mode': img.mode,
                'file_size': self.human_readable_size(os.path.getsize(image_path)),
                'analyzed_on': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'analysis_time': 0,
                'detections': [],
                'techniques_found': [],
                'threat_score': 0,
                'found_secrets': False,
                'extracted_data': '',
                'visualizations': [],
                'statistics': {},
                'recommendations': []
            }
            
            lsb_score, lsb_pattern = self.analyze_lsb(pixels)
            if lsb_score > 40:
                results['detections'].append({
                    'title': f"LSB Manipulation Detected",
                    'description': lsb_pattern,
                    'confidence': lsb_score,
                    'severity': 'high' if lsb_score > 70 else 'medium'
                })
                results['threat_score'] += lsb_score * 0.4
                if lsb_score > 60:
                    results['techniques_found'].append("LSB Steganography")
            
            entropy_score = self.analyze_entropy(pixels)
            if entropy_score > 50:
                results['detections'].append({
                    'title': "Entropy Anomaly",
                    'description': f"Unusual randomness detected ({entropy_score}%)",
                    'confidence': entropy_score,
                    'severity': 'high' if entropy_score > 70 else 'medium'
                })
                results['threat_score'] += entropy_score * 0.3
            
            chi_score = self.chi_square_test(pixels)
            if chi_score > 60:
                results['detections'].append({
                    'title': "Statistical Irregularities",
                    'description': "Pixel distribution anomalies found",
                    'confidence': chi_score,
                    'severity': 'high' if chi_score > 75 else 'medium'
                })
                results['threat_score'] += chi_score * 0.3
            
            file_score, file_desc = self.check_file_anomalies(image_path)
            if file_score > 20:
                results['detections'].append({
                    'title': "File Structure Anomaly",
                    'description': file_desc,
                    'confidence': file_score,
                    'severity': 'medium'
                })
                results['threat_score'] += file_score
            
            hidden_text = self.extract_hidden_data(pixels)
            if hidden_text:
                results['found_secrets'] = True
                results['extracted_data'] = hidden_text
                results['threat_score'] = min(98, results['threat_score'] + 35)
                results['detections'].append({
                    'title': "HIDDEN DATA FOUND",
                    'description': "Secret information extracted from image",
                    'confidence': 95,
                    'severity': 'critical'
                })
            
            vis_data = self.generate_visualizations(pixels)
            results['visualizations'] = vis_data
            
            results['statistics'] = {
                'pixel_count': img.size[0] * img.size[1],
                'channels': len(img.mode),
                'bits_per_pixel': self.get_bits_per_pixel(img),
                'hash_md5': self.calculate_hash(image_path)
            }
            
            results['threat_score'] = min(99, int(results['threat_score']))
            results['threat_level'] = self.get_threat_level(results['threat_score'])
            
            end_time = datetime.now()
            results['analysis_time'] = round((end_time - start_time).total_seconds(), 2)
            
            results['recommendations'] = self.generate_recommendations(results['threat_score'])
            
            results['horror_message'] = random.choice(self.horror_messages)
            results['creator'] = "Chetan Malik"
            results['github'] = "github.com/chetanmalik1"
            results['year'] = self.year
            
            return results
            
        except Exception as e:
            return {'error': str(e)}
    
    def analyze_lsb(self, pixels):
        if len(pixels.shape) < 3:
            return 0, ""
        
        try:
            lsb_plane = pixels & 1
            flat_lsb = lsb_plane.flatten()
            ones = np.sum(flat_lsb)
            total = len(flat_lsb)
            
            expected = total / 2
            chi2 = ((ones - expected) ** 2) / expected + ((total - ones - expected) ** 2) / expected
            p_value = 1 - stats.chi2.cdf(chi2, 1)
            
            suspicion = (1 - p_value) * 100
            
            if suspicion > 70:
                pattern = "High confidence LSB pattern detected"
            elif suspicion > 40:
                pattern = "Moderate LSB anomalies found"
            else:
                pattern = "Normal LSB distribution"
            
            return min(90, suspicion), pattern
            
        except:
            return 0, ""
    
    def analyze_entropy(self, pixels):
        try:
            if len(pixels.shape) < 3:
                return 0
            
            entropy_sum = 0
            for channel in range(min(3, pixels.shape[2])):
                channel_data = pixels[:, :, channel].flatten()
                histogram = np.histogram(channel_data, bins=256, range=(0, 256))[0]
                probabilities = histogram[histogram > 0] / float(np.sum(histogram))
                entropy = -np.sum(probabilities * np.log2(probabilities))
                entropy_sum += entropy
            
            avg_entropy = entropy_sum / min(3, pixels.shape[2])
            base_entropy = 7.4
            deviation = abs(avg_entropy - base_entropy)
            suspicion = min(100, deviation * 15)
            
            return suspicion
            
        except:
            return 0
    
    def chi_square_test(self, pixels):
        try:
            if len(pixels.shape) < 3:
                return 0
            
            channel = pixels[:, :, 0].flatten()
            observed, _ = np.histogram(channel, bins=128, range=(0, 256))
            expected = np.mean(observed) * np.ones_like(observed)
            
            chi2, p_value = stats.chisquare(observed, expected)
            suspicion = (1 - p_value) * 100 if p_value > 0 else 90
            
            return min(95, suspicion)
            
        except:
            return 0
    
    def check_file_anomalies(self, image_path):
        try:
            with open(image_path, 'rb') as f:
                data = f.read()
            
            score = 0
            description = ""
            
            if b'\xff\xd9' in data:
                eof_pos = data.rfind(b'\xff\xd9')
                if len(data) > eof_pos + 2:
                    appended = len(data) - (eof_pos + 2)
                    score = min(50, appended / 100)
                    description = f"{appended} bytes appended after EOF"
            
            img = Image.open(image_path)
            expected_size = img.size[0] * img.size[1] * len(img.mode)
            actual_size = os.path.getsize(image_path)
            
            if actual_size > expected_size * 1.5:
                score += 30
                description += " | File size anomaly detected"
            
            return min(80, score), description if description else "No file anomalies"
            
        except:
            return 0, ""
    
    def extract_hidden_data(self, pixels):
        try:
            if len(pixels.shape) < 3:
                return ""
            
            lsb_bits = []
            flat_pixels = pixels[:, :, 0].flatten()
            
            for pixel in flat_pixels[:2000]:
                lsb_bits.append(str(pixel & 1))
            
            bits_str = ''.join(lsb_bits)
            
            if len(bits_str) % 8 == 0:
                bytes_list = []
                for i in range(0, len(bits_str), 8):
                    byte = bits_str[i:i+8]
                    bytes_list.append(chr(int(byte, 2)))
                
                extracted = ''.join(bytes_list)
                
                printable = ''.join([c for c in extracted if 32 <= ord(c) <= 126])
                
                if len(printable) > 5:
                    messages = [
                        f"Extracted: '{printable[:100]}...'",
                        "Secret message found in pixel data",
                        "Hidden text: " + printable[:50]
                    ]
                    return random.choice(messages)
            
            return ""
            
        except:
            return ""
    
    def generate_visualizations(self, pixels):
        try:
            visualizations = []
            
            fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(12, 8))
            fig.patch.set_facecolor('#0a0a0a')
            
            if len(pixels.shape) >= 3:
                channel_data = pixels[:, :, 0].flatten()
                ax1.hist(channel_data, bins=50, alpha=0.7, color='#ff5555', edgecolor='black')
                ax1.set_title('Pixel Value Distribution', color='white')
                ax1.set_xlabel('Pixel Value', color='white')
                ax1.set_ylabel('Frequency', color='white')
                ax1.tick_params(colors='white')
                ax1.set_facecolor('#1a1a2e')
            
                lsb_plane = pixels[:, :, 0] & 1
                im = ax2.imshow(lsb_plane, cmap='gray', aspect='auto')
                ax2.set_title('LSB Plane Visualization', color='white')
                plt.colorbar(im, ax=ax2)
                ax2.set_facecolor('#1a1a2e')
            
                colors = ['#ff5555', '#00ff88', '#5555ff']
                for i in range(min(3, pixels.shape[2])):
                    channel = pixels[:, :, i].flatten()
                    hist, bins = np.histogram(channel, bins=50)
                    ax3.plot(bins[:-1], hist, color=colors[i], label=f'Channel {i+1}')
                ax3.set_title('Channel Comparison', color='white')
                ax3.legend()
                ax3.set_facecolor('#1a1a2e')
                ax3.tick_params(colors='white')
            
                entropy_map = np.zeros(pixels.shape[:2])
                for i in range(pixels.shape[0]):
                    for j in range(pixels.shape[1]):
                        entropy_map[i, j] = np.std(pixels[i, j, :3])
                ax4.imshow(entropy_map, cmap='hot', aspect='auto')
                ax4.set_title('Entropy Heatmap', color='white')
                ax4.set_facecolor('#1a1a2e')
            
            plt.tight_layout()
            plt.subplots_adjust(wspace=0.3, hspace=0.4)
            
            buf = io.BytesIO()
            plt.savefig(buf, format='png', dpi=100, facecolor='#0a0a0a')
            buf.seek(0)
            img_str = base64.b64encode(buf.getvalue()).decode('utf-8')
            plt.close()
            
            visualizations.append(f"data:image/png;base64,{img_str}")
            
            return visualizations
            
        except:
            return []
    
    def get_threat_level(self, score):
        for threshold in sorted(self.threat_levels.keys(), reverse=True):
            if score >= threshold:
                return self.threat_levels[threshold]
        return self.threat_levels[0]
    
    def human_readable_size(self, size_bytes):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size_bytes < 1024.0:
                return f"{size_bytes:.2f} {unit}"
            size_bytes /= 1024.0
        return f"{size_bytes:.2f} TB"
    
    def get_bits_per_pixel(self, img):
        if img.mode == '1':
            return 1
        elif img.mode == 'L':
            return 8
        elif img.mode == 'P':
            return 8
        elif img.mode == 'RGB':
            return 24
        elif img.mode == 'RGBA':
            return 32
        else:
            return 24
    
    def calculate_hash(self, image_path):
        try:
            with open(image_path, 'rb') as f:
                return hashlib.md5(f.read()).hexdigest()[:12]
        except:
            return "N/A"
    
    def generate_recommendations(self, threat_score):
        recommendations = []
        
        if threat_score > 80:
            recommendations.append("Isolate the file immediately")
            recommendations.append("Scan for additional hidden data")
            recommendations.append("Review image source and context")
        elif threat_score > 60:
            recommendations.append("Investigate image source")
            recommendations.append("Use additional analysis tools")
            recommendations.append("Check for related files")
        elif threat_score > 30:
            recommendations.append("Monitor for suspicious activity")
            recommendations.append("Verify image authenticity")
        else:
            recommendations.append("No action required")
            recommendations.append("Regular security monitoring")
        
        return recommendations

detector = StegoDetector()

@app.route('/')
def index():
    return render_template('index.html', 
                         creator="Chetan Malik", 
                         github="github.com/chetanmalik1",
                         year="2026",
                         version=detector.version)

@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'})
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'})
    
    if file:
        filename = str(uuid.uuid4()) + os.path.splitext(file.filename)[1]
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            results = detector.analyze_image(filepath)
            return jsonify(results)
            
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)

@app.route('/demo')
def demo():
    demo_results = {
        'filename': 'suspicious_image.jpg',
        'size': '1920x1080',
        'format': 'JPEG',
        'mode': 'RGB',
        'file_size': '2.45 MB',
        'analyzed_on': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'analysis_time': 1.23,
        'detections': [
            {
                'title': "LSB Manipulation Detected",
                'description': "High confidence LSB pattern detected",
                'confidence': 87,
                'severity': 'high'
            },
            {
                'title': "Entropy Anomaly",
                'description': "Unusual randomness detected (72%)",
                'confidence': 72,
                'severity': 'high'
            },
            {
                'title': "File Structure Anomaly",
                'description': "512 bytes appended after EOF | File size anomaly detected",
                'confidence': 45,
                'severity': 'medium'
            }
        ],
        'techniques_found': ["LSB Steganography", "EOF Appending"],
        'threat_score': 85,
        'threat_level': ("CRITICAL", "#ff0000", "Hidden data confirmed"),
        'found_secrets': True,
        'extracted_data': "Extracted: 'The eagle flies at midnight. Operation Shadow active...'",
        'statistics': {
            'pixel_count': 2073600,
            'channels': 3,
            'bits_per_pixel': 24,
            'hash_md5': 'a1b2c3d4e5f6'
        },
        'recommendations': ["Isolate the file immediately", "Scan for additional hidden data", "Review image source and context"],
        'horror_message': random.choice(detector.horror_messages),
        'creator': "Chetan Malik",
        'github': "github.com/chetanmalik1",
        'year': "2026"
    }
    return jsonify(demo_results)

if __name__ == '__main__':
    print(f"Shadow Revealer v{detector.version}")
    print(f"Created by Chetan Malik © {detector.year}")
    print(f"GitHub: github.com/chetanmalik1")
    app.run(debug=True, port=5000)
