"""
Web interface for the Strategic Copilot model
"""
from flask import Flask, render_template, request, jsonify, render_template_string
from enhanced_strategic_copilot import EnhancedStrategicCopilot
import json

app = Flask(__name__)
copilot = EnhancedStrategicCopilot()

# HTML template for the web interface
HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Strategic Copilot</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        
        body {
            background: linear-gradient(135deg, #1a2a6c, #2c3e50);
            color: #fff;
            min-height: 100vh;
            padding: 20px;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        header {
            text-align: center;
            padding: 30px 0;
        }
        
        h1 {
            font-size: 2.5rem;
            margin-bottom: 10px;
            background: linear-gradient(90deg, #00c9ff, #92fe9d);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            text-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        .subtitle {
            font-size: 1.2rem;
            opacity: 0.9;
            margin-bottom: 30px;
        }
        
        .input-section {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .input-group {
            display: flex;
            gap: 15px;
        }
        
        #question {
            flex: 1;
            padding: 15px 20px;
            border: none;
            border-radius: 50px;
            background: rgba(255, 255, 255, 0.15);
            color: white;
            font-size: 1.1rem;
            outline: none;
            transition: all 0.3s ease;
        }
        
        #question:focus {
            background: rgba(255, 255, 255, 0.25);
            box-shadow: 0 0 0 3px rgba(0, 201, 255, 0.5);
        }
        
        #question::placeholder {
            color: rgba(255, 255, 255, 0.7);
        }
        
        button {
            padding: 15px 30px;
            border: none;
            border-radius: 50px;
            background: linear-gradient(90deg, #00c9ff, #92fe9d);
            color: #1a2a6c;
            font-weight: bold;
            font-size: 1.1rem;
            cursor: pointer;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(0, 201, 255, 0.3);
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 201, 255, 0.5);
        }
        
        button:active {
            transform: translateY(0);
        }
        
        button:disabled {
            background: linear-gradient(90deg, #6c757d, #495057);
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }
        
        .examples {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 20px;
            margin-top: 25px;
        }
        
        .example-card {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 10px;
            padding: 20px;
            cursor: pointer;
            transition: all 0.3s ease;
            border: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        .example-card:hover {
            background: rgba(255, 255, 255, 0.1);
            transform: translateY(-3px);
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.2);
        }
        
        .example-card h3 {
            margin-bottom: 10px;
            color: #00c9ff;
        }
        
        .results-section {
            background: rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
            border: 1px solid rgba(255, 255, 255, 0.1);
            margin-bottom: 30px;
            display: none;
        }
        
        .loading {
            text-align: center;
            padding: 30px;
        }
        
        .spinner {
            border: 4px solid rgba(255, 255, 255, 0.3);
            border-radius: 50%;
            border-top: 4px solid #00c9ff;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        .report-section {
            margin-top: 20px;
        }
        
        .report-title {
            font-size: 1.8rem;
            margin-bottom: 20px;
            color: #92fe9d;
            text-align: center;
        }
        
        .report-content {
            background: rgba(0, 0, 0, 0.2);
            border-radius: 10px;
            padding: 25px;
        }
        
        .report-section h2 {
            color: #00c9ff;
            margin: 20px 0 15px;
            padding-bottom: 10px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        .insight-list {
            padding-left: 20px;
        }
        
        .insight-list li {
            margin-bottom: 10px;
            line-height: 1.6;
        }
        
        .recommendation {
            background: linear-gradient(90deg, rgba(0, 201, 255, 0.2), rgba(146, 254, 157, 0.2));
            border-radius: 10px;
            padding: 20px;
            text-align: center;
            margin: 20px 0;
            font-size: 1.5rem;
            font-weight: bold;
        }
        
        .roadmap-item {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 8px;
            padding: 15px;
            margin-bottom: 15px;
        }
        
        .roadmap-item h3 {
            color: #92fe9d;
            margin-bottom: 8px;
        }
        
        footer {
            text-align: center;
            padding: 20px;
            opacity: 0.7;
            font-size: 0.9rem;
        }
        
        @media (max-width: 768px) {
            .input-group {
                flex-direction: column;
            }
            
            button {
                width: 100%;
            }
            
            h1 {
                font-size: 2rem;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>🤖 Strategic Copilot</h1>
            <p class="subtitle">AI-powered strategic decision making using Perplexity Research & Copilot Analysis</p>
        </header>
        
        <section class="input-section">
            <div class="input-group">
                <input type="text" id="question" placeholder="Enter your strategic business question..." autocomplete="off">
                <button id="analyze-btn">Analyze Strategy</button>
            </div>
            
            <div class="examples">
                <div class="example-card" onclick="setExample('Should we expand our e-commerce platform to include AI-powered personalized product recommendations?')">
                    <h3>E-commerce Personalization</h3>
                    <p>Should we expand our e-commerce platform to include AI-powered personalized product recommendations?</p>
                </div>
                <div class="example-card" onclick="setExample('Should we offer subscription services for our software?')">
                    <h3>Software Subscription Model</h3>
                    <p>Should we offer subscription services for our software?</p>
                </div>
                <div class="example-card" onclick="setExample('Should we invest in developing an AI-powered healthcare diagnostics platform?')">
                    <h3>Healthcare AI Platform</h3>
                    <p>Should we invest in developing an AI-powered healthcare diagnostics platform?</p>
                </div>
            </div>
        </section>
        
        <section class="results-section" id="results-section">
            <div class="loading" id="loading">
                <div class="spinner"></div>
                <p>Analyzing your strategic question...</p>
                <p id="progress-text">Conducting market research...</p>
            </div>
            
            <div class="report-section" id="report-section" style="display: none;">
                <h1 class="report-title" id="report-title">Strategic Decision Report</h1>
                <div class="report-content" id="report-content">
                    <!-- Report content will be inserted here -->
                </div>
            </div>
        </section>
        
        <footer>
            <p>Powered by Perplexity API Research & Microsoft Copilot Analysis</p>
        </footer>
    </div>

    <script>
        const questionInput = document.getElementById('question');
        const analyzeBtn = document.getElementById('analyze-btn');
        const resultsSection = document.getElementById('results-section');
        const loadingDiv = document.getElementById('loading');
        const progressText = document.getElementById('progress-text');
        const reportSection = document.getElementById('report-section');
        const reportTitle = document.getElementById('report-title');
        const reportContent = document.getElementById('report-content');
        
        function setExample(question) {
            questionInput.value = question;
        }
        
        analyzeBtn.addEventListener('click', async () => {
            const question = questionInput.value.trim();
            if (!question) {
                alert('Please enter a strategic question');
                return;
            }
            
            // Show results section and loading indicator
            resultsSection.style.display = 'block';
            loadingDiv.style.display = 'block';
            reportSection.style.display = 'none';
            analyzeBtn.disabled = true;
            
            try {
                // Update progress text
                progressText.textContent = 'Conducting market research...';
                
                // Send request to backend
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ question })
                });
                
                if (!response.ok) {
                    throw new Error(`HTTP error! status: ${response.status}`);
                }
                
                // Update progress text
                progressText.textContent = 'Generating strategic report...';
                
                const data = await response.json();
                
                // Hide loading, show report
                loadingDiv.style.display = 'none';
                reportSection.style.display = 'block';
                
                // Populate report with enhanced structure
                reportTitle.textContent = data.title_page ? data.title_page.title : 'Strategic Report';
                reportContent.innerHTML = `
                    <h2>📝 Executive Summary</h2>
                    <p>${data.executive_summary || 'No summary available'}</p>
                                    
                    <h2>🔍 Market Highlights</h2>
                    <div class="insight-list">
                        <h3>Key Trends</h3>
                        <ul>
                            ${(data.market_highlights && data.market_highlights.key_trends ? data.market_highlights.key_trends : []).map(trend => `<li>${trend}</li>`).join('')}
                        </ul>
                        <h3>Competitive Insights</h3>
                        <ul>
                            ${(data.market_highlights && data.market_highlights.competitive_insights ? data.market_highlights.competitive_insights : []).map(competitor => `<li>${competitor}</li>`).join('')}
                        </ul>
                    </div>
                                    
                    <h2>✅ Strategic Recommendation</h2>
                    <div class="recommendation">${data.decision_and_justification ? data.decision_and_justification.recommendation : 'NO-GO'}</div>
                    <p><strong>Rationale:</strong> ${data.decision_and_justification ? data.decision_and_justification.rationale : 'No rationale provided'}</p>
                                    
                    <h2>📈 Opportunity Score</h2>
                    <p>${(data.strategic_analysis && data.strategic_analysis.opportunity_score) ? data.strategic_analysis.opportunity_score : 'N/A'}/100</p>
                                    
                    <h2>🚀 Execution Roadmap</h2>
                    ${Object.entries((data.execution_roadmap && data.execution_roadmap.execution_roadmap) ? data.execution_roadmap.execution_roadmap : {}).map(([timeframe, action]) => `
                        <div class="roadmap-item">
                            <h3>${timeframe.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase())}</h3>
                            <p>${action}</p>
                        </div>
                    `).join('')}
                                    
                    <h2>🎯 Final Verdict</h2>
                    <p>${data.final_verdict || 'No verdict available'}</p>
                `;
            } catch (error) {
                console.error('Error:', error);
                loadingDiv.style.display = 'none';
                reportSection.style.display = 'block';
                reportContent.innerHTML = `
                    <h2>Error</h2>
                    <p>Failed to analyze your question: ${error.message}</p>
                    <p>Please try again later.</p>
                `;
            } finally {
                analyzeBtn.disabled = false;
            }
        });
        
        // Allow Enter key to submit
        questionInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                analyzeBtn.click();
            }
        });
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        data = request.get_json()
        question = data.get('question', '')
        
        if not question:
            return jsonify({'error': 'No question provided'}), 400
        
        # Run the enhanced strategic analysis
        report = copilot.execute_full_analysis(question)
        
        # Return the report data
        return jsonify(report)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting Strategic Copilot Web Interface...")
    print("📍 Open your browser to http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)