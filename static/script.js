// Global Variables
let imagesAnalyzed = 0;
let threatsFound = 0;

// Initialize on page load
document.addEventListener('DOMContentLoaded', function() {
    updateLiveTime();
    setInterval(updateLiveTime, 1000);
    
    // Initialize upload zone
    const uploadZone = document.getElementById('uploadZone');
    const fileInput = document.getElementById('fileInput');
    
    uploadZone.addEventListener('dragover', function(e) {
        e.preventDefault();
        uploadZone.style.borderColor = '#00ff88';
        uploadZone.style.background = 'rgba(0, 255, 136, 0.1)';
    });
    
    uploadZone.addEventListener('dragleave', function() {
        uploadZone.style.borderColor = 'rgba(0, 255, 136, 0.3)';
        uploadZone.style.background = 'transparent';
    });
    
    uploadZone.addEventListener('drop', function(e) {
        e.preventDefault();
        uploadZone.style.borderColor = 'rgba(0, 255, 136, 0.3)';
        uploadZone.style.background = 'transparent';
        
        if (e.dataTransfer.files.length) {
            fileInput.files = e.dataTransfer.files;
            uploadImage();
        }
    });
    
    fileInput.addEventListener('change', uploadImage);
    
    // Initialize empty states
    updateQuickStats();
});

// Update live time
function updateLiveTime() {
    const now = new Date();
    const timeString = now.toUTCString().split(' ')[4];
    document.getElementById('liveTime').textContent = `${timeString} UTC`;
}

// Upload and analyze image
function uploadImage() {
    const fileInput = document.getElementById('fileInput');
    const file = fileInput.files[0];
    
    if (!file) return;
    
    const allowedTypes = ['image/png', 'image/jpeg', 'image/jpg', 'image/bmp'];
    if (!allowedTypes.includes(file.type)) {
        showNotification('Only image files are allowed!', 'error');
        return;
    }
    
    // Show loading overlay
    showLoading();
    
    const formData = new FormData();
    formData.append('file', file);
    
    fetch('/upload', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        hideLoading();
        if (data.error) {
            showNotification(data.error, 'error');
            return;
        }
        
        imagesAnalyzed++;
        if (data.threat_score > 30) {
            threatsFound++;
        }
        
        updateQuickStats();
        displayResults(data);
    })
    .catch(error => {
        hideLoading();
        console.error('Error:', error);
        showNotification('Failed to analyze image', 'error');
    });
}

// Run demo analysis
function runDemo() {
    showLoading();
    
    fetch('/demo')
    .then(response => response.json())
    .then(data => {
        setTimeout(() => {
            hideLoading();
            imagesAnalyzed++;
            threatsFound++;
            updateQuickStats();
            displayResults(data);
        }, 1500);
    })
    .catch(error => {
        hideLoading();
        console.error('Error:', error);
    });
}

// Clear analysis
function clearAnalysis() {
    document.getElementById('analysisTime').textContent = '--:--:--';
    document.getElementById('threatTitle').textContent = 'AWAITING ANALYSIS';
    document.getElementById('threatDescription').textContent = 'Upload an image to begin detection';
    document.getElementById('threatScore').textContent = '0%';
    document.getElementById('meterFill').style.width = '0%';
    document.getElementById('detectionCount').textContent = '0';
    document.getElementById('detectionsContainer').innerHTML = `
        <div class="empty-state">
            <i class="fas fa-search"></i>
            <p>No detections yet. Upload an image to scan for hidden data.</p>
        </div>
    `;
    
    // Clear statistics
    const statIds = ['Filename', 'Dimensions', 'Format', 'Size', 'Hash', 'Channels'];
    statIds.forEach(id => {
        document.getElementById(`stat${id}`).textContent = '-';
    });
    
    // Clear visualization
    document.getElementById('vizContainer').innerHTML = `
        <div class="viz-placeholder">
            <i class="fas fa-image"></i>
            <p>Visual evidence will appear here</p>
        </div>
    `;
    
    // Hide secrets card
    document.getElementById('secretsCard').style.display = 'none';
    
    // Reset recommendations
    document.getElementById('recommendationsList').innerHTML = `
        <div class="recommendation">
            <i class="fas fa-check-circle"></i>
            <span>Upload an image to get started</span>
        </div>
    `;
    
    // Set default horror message
    document.getElementById('horrorMessage').querySelector('.message-text').textContent = 
        'The shadows hold encrypted whispers...';
    
    // Reset threat tags
    document.querySelectorAll('.threat-tag').forEach(tag => {
        tag.classList.remove('active');
    });
    
    showNotification('Analysis cleared', 'success');
}

// Display analysis results
function displayResults(data) {
    // Update analysis time
    document.getElementById('analysisTime').textContent = data.analyzed_on.split(' ')[1];
    
    // Update threat level
    const threatLevel = data.threat_level;
    document.getElementById('threatTitle').textContent = threatLevel[0];
    document.getElementById('threatDescription').textContent = threatLevel[2];
    document.getElementById('threatScore').textContent = data.threat_score + '%';
    document.getElementById('threatScore').style.color = threatLevel[1];
    document.getElementById('threatScore').style.textShadow = `0 0 20px ${threatLevel[1]}`;
    
    // Update threat meter
    document.getElementById('meterFill').style.width = data.threat_score + '%';
    document.getElementById('meterFill').style.background = 
        `linear-gradient(90deg, #00ff88 ${Math.min(data.threat_score, 25)}%, #ffaa00 ${Math.min(data.threat_score, 50)}%, #ff5555 ${Math.min(data.threat_score, 75)}%, #ff0000 ${data.threat_score}%)`;
    
    // Update active threat tag
    document.querySelectorAll('.threat-tag').forEach(tag => {
        tag.classList.remove('active');
    });
    
    if (data.threat_score >= 80) {
        document.querySelector('.threat-tag.critical').classList.add('active');
    } else if (data.threat_score >= 60) {
        document.querySelector('.threat-tag.dangerous').classList.add('active');
    } else if (data.threat_score >= 30) {
        document.querySelector('.threat-tag.suspicious').classList.add('active');
    } else {
        document.querySelector('.threat-tag.safe').classList.add('active');
    }
    
    // Update detections
    const detectionsContainer = document.getElementById('detectionsContainer');
    detectionsContainer.innerHTML = '';
    
    if (data.detections && data.detections.length > 0) {
        document.getElementById('detectionCount').textContent = data.detections.length;
        
        data.detections.forEach((detection, index) => {
            const detectionCard = document.createElement('div');
            detectionCard.className = `detection-card ${detection.severity}`;
            detectionCard.style.animationDelay = `${index * 0.1}s`;
            
            detectionCard.innerHTML = `
                <div class="detection-header">
                    <div class="detection-title">${detection.title}</div>
                    <div class="detection-confidence">${detection.confidence}%</div>
                </div>
                <div class="detection-description">${detection.description}</div>
            `;
            
            detectionsContainer.appendChild(detectionCard);
        });
    } else {
        detectionsContainer.innerHTML = `
            <div class="empty-state">
                <i class="fas fa-check-circle"></i>
                <p>No anomalies detected. Image appears clean.</p>
            </div>
        `;
        document.getElementById('detectionCount').textContent = '0';
    }
    
    // Update statistics
    document.getElementById('statFilename').textContent = data.filename;
    document.getElementById('statDimensions').textContent = data.size;
    document.getElementById('statFormat').textContent = data.format;
    document.getElementById('statSize').textContent = data.file_size;
    document.getElementById('statHash').textContent = data.statistics?.hash_md5 || 'N/A';
    document.getElementById('statChannels').textContent = data.statistics?.channels || 'N/A';
    
    // Update visualization
    const vizContainer = document.getElementById('vizContainer');
    if (data.visualizations && data.visualizations.length > 0) {
        vizContainer.innerHTML = `<img src="${data.visualizations[0]}" alt="Visual Analysis" style="width:100%;border-radius:8px;">`;
    }
    
    // Update secrets
    if (data.found_secrets && data.extracted_data) {
        const secretsCard = document.getElementById('secretsCard');
        const secretsContent = document.getElementById('secretsContent');
        
        secretsCard.style.display = 'block';
        secretsContent.textContent = data.extracted_data;
        
        // Add glitch animation
        secretsCard.style.animation = 'glitch 0.5s 3';
        setTimeout(() => {
            secretsCard.style.animation = '';
        }, 1500);
    } else {
        document.getElementById('secretsCard').style.display = 'none';
    }
    
    // Update recommendations
    const recommendationsList = document.getElementById('recommendationsList');
    recommendationsList.innerHTML = '';
    
    if (data.recommendations && data.recommendations.length > 0) {
        data.recommendations.forEach(recommendation => {
            const recElement = document.createElement('div');
            recElement.className = 'recommendation';
            recElement.innerHTML = `
                <i class="fas fa-check-circle"></i>
                <span>${recommendation}</span>
            `;
            recommendationsList.appendChild(recElement);
        });
    }
    
    // Update horror message
    if (data.horror_message) {
        document.getElementById('horrorMessage').querySelector('.message-text').textContent = data.horror_message;
    }
    
    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({ 
        behavior: 'smooth',
        block: 'start'
    });
    
    // Show notification
    if (data.threat_score > 60) {
        showNotification(`High threat detected: ${threatLevel[0]}`, 'warning');
    } else {
        showNotification('Analysis complete', 'success');
    }
}

// Update quick stats
function updateQuickStats() {
    document.querySelectorAll('.stat-value')[0].textContent = imagesAnalyzed;
    const threatPercentage = imagesAnalyzed > 0 ? Math.round((threatsFound / imagesAnalyzed) * 100) : 0;
    document.querySelectorAll('.stat-value')[1].textContent = threatPercentage + '%';
}

// Show loading overlay
function showLoading() {
    const overlay = document.getElementById('loadingOverlay');
    overlay.style.display = 'flex';
    
    // Random loading messages
    const messages = [
        'Scanning LSB patterns...',
        'Analyzing pixel distribution...',
        'Checking file structure...',
        'Running statistical tests...',
        'Generating visual evidence...',
        'Searching for hidden data...'
    ];
    
    const randomMessage = messages[Math.floor(Math.random() * messages.length)];
    document.querySelector('.loading-text p').textContent = randomMessage;
}

// Hide loading overlay
function hideLoading() {
    document.getElementById('loadingOverlay').style.display = 'none';
}

// Show notification
function showNotification(message, type = 'info') {
    // Remove existing notification
    const existingNotification = document.querySelector('.notification');
    if (existingNotification) {
        existingNotification.remove();
    }
    
    // Create notification
    const notification = document.createElement('div');
    notification.className = `notification ${type}`;
    notification.innerHTML = `
        <i class="fas fa-${type === 'error' ? 'exclamation-circle' : type === 'warning' ? 'exclamation-triangle' : 'check-circle'}"></i>
        <span>${message}</span>
    `;
    
    // Add styles
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 15px 20px;
        background: ${type === 'error' ? 'rgba(255, 85, 85, 0.9)' : type === 'warning' ? 'rgba(255, 170, 0, 0.9)' : 'rgba(0, 255, 136, 0.9)'};
        color: white;
        border-radius: 8px;
        display: flex;
        align-items: center;
        gap: 10px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        z-index: 1001;
        animation: slideIn 0.3s ease;
        backdrop-filter: blur(10px);
        border: 1px solid ${type === 'error' ? 'rgba(255, 85, 85, 0.3)' : type === 'warning' ? 'rgba(255, 170, 0, 0.3)' : 'rgba(0, 255, 136, 0.3)'};
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.3);
    `;
    
    document.body.appendChild(notification);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 5000);
}

// Modal functions
function showAbout() {
    document.getElementById('aboutModal').style.display = 'flex';
}

function closeAbout() {
    document.getElementById('aboutModal').style.display = 'none';
}

function showHelp() {
    showNotification('Upload an image to detect hidden steganography data. Use Demo mode to see example results.', 'info');
}

// Add CSS animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from { transform: translateX(100%); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes slideOut {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(100%); opacity: 0; }
    }
`;
document.head.appendChild(style);