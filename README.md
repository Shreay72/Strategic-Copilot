# Enhanced Strategic Copilot

An AI-powered strategic decision-making system that operates as a dual-agent system:
- **Research Intelligence Agent** (Perplexity API) for live market research
- **Strategic Reasoning Agent** (Microsoft Copilot / Azure OpenAI) for analysis and planning

## Features

### 4-Phase Executive Decision Framework

1. **Market & Environment Intelligence**
   - Live web research using Perplexity API
   - Market trends identification
   - Competitive landscape mapping
   - Customer insights and adoption barriers
   - Quantitative metrics extraction

2. **Strategic Analysis & Decision Intelligence**
   - Research synthesis and interpretation
   - Multi-dimensional feasibility assessment
   - Opportunity scoring (0-100 readiness index)
   - Scenario analysis (Best/Base/Worst case)
   - Strategic decision framework (GO/PILOT/NO-GO)

3. **Execution Strategy & Roadmap**
   - Clear strategic objectives
   - 30-60-90 day execution plans
   - Resource requirements identification
   - Success metrics and KPIs
   - Risk monitoring indicators

4. **Executive Communication & Reporting**
   - Professional consulting-style reports
   - Data-backed insights
   - Actionable conclusions
   - Traceability from research to decision

## Interfaces

### Web Interface (ChatGPT-like)
Access the web interface at `http://localhost:5000` after running the application.

### Command-Line Interface
```bash
python cli_interface.py "Should we expand to European markets?" \
  --target-market "E-commerce" \
  --geography "Europe" \
  --budget "$2M-$5M" \
  --time-horizon "12-18 months" \
  --risk-appetite Medium
```

### Python API
```python
from enhanced_strategic_copilot import EnhancedStrategicCopilot

copilot = EnhancedStrategicCopilot()
report = copilot.execute_full_analysis("Your strategic question here")
```

## Requirements

- Python 3.7+
- Perplexity API key
- Microsoft Copilot API key

## Installation

1. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file with your API keys:
   ```
   PERPLEXITY_API_KEY=your_perplexity_api_key
   COPILOT_API_KEY=your_copilot_api_key
   ```

## Usage

### Web Interface
```bash
python web_app.py
```
Then open `http://localhost:5000` in your browser.

### CLI Interface
```bash
python cli_interface.py "Your strategic question"
```

### Python API
```python
from enhanced_strategic_copilot import EnhancedStrategicCopilot

copilot = EnhancedStrategicCopilot()
report = copilot.execute_full_analysis("Should we invest in AI customer service?")
```

## Project Structure

- `research_agent.py` - Perplexity API integration for market research
- `decision_agent.py` - Copilot API integration for strategic analysis
- `enhanced_strategic_copilot.py` - Main orchestrator implementing the 4-phase framework
- `web_app.py` - Flask web interface
- `cli_interface.py` - Command-line interface
- `models.py` - Data models and structures

## License

This project is licensed under the MIT License.