# Communication Bridge AI - Pitch Deck

Professional Streamlit presentation for the Communication Bridge AI EdTech startup pitch deck.

## 🚀 Quick Start

### Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

**Note:** If you already had the dependencies installed, make sure to install the new Plotly requirement:
```bash
pip install plotly>=5.17.0
```

### Running the Presentation

Run the Streamlit app:
```bash
streamlit run pitch_deck.py
```

The presentation will open in your default web browser at `http://localhost:8501`

## 📊 Features

- **15 Professional Slides** covering all aspects of your pitch
- **Interactive Navigation** via sidebar with Previous/Next buttons
- **Professional Styling** with custom CSS, animations, and modern design
- **Responsive Layout** that works on different screen sizes
- **Interactive Charts & Visualizations** using Plotly:
  - Revenue growth bar charts and projections
  - Market size funnel diagrams
  - User distribution charts
  - Accuracy comparison benchmarks
  - Impact metrics with multi-line graphs
  - UN SDG radar charts
  - Fund allocation donut and waterfall charts
  - Growth trajectory visualizations
- **Animated Elements** with smooth transitions and hover effects
- **Enhanced Readability** - improved text clarity in cards with better contrast
- **Progress Indicators** showing milestone completion
- **Visual Metrics** with cards, gauges, and highlighted sections
- **Easy to Customize** - all content in one Python file

## 📑 Slide Overview

1. **Cover** - Title and contact information
2. **The Problem** - Market pain points and statistics
3. **Our Solution** - AI-powered platform overview
4. **Product Demo** - How the system works
5. **Target Market** - Market size and opportunity
6. **Business Model** - Revenue streams and projections
7. **Competitive Advantage** - Why you win
8. **Traction & Milestones** - Achievements and roadmap
9. **Team** - Founding team and advisors
10. **Funding Ask** - Investment opportunity details
11. **Growth Strategy** - Go-to-market phases
12. **Social Impact** - Community benefits and SDG alignment
13. **Risks & Mitigation** - Addressing challenges
14. **The Ask** - Call to action
15. **Contact** - Contact information and resources

## 🎨 Customization

### Updating Content

Edit `pitch_deck.py` to customize:
- Contact information
- Team member details
- Specific numbers and metrics
- Add your demo video/screenshot links
- Update company branding colors

### Styling

The custom CSS is in the `st.markdown()` section at the top of the file. Modify colors, fonts, and spacing to match your brand.

### Adding Images

To add images (logos, screenshots, charts):
```python
st.image("path/to/image.png", caption="Description")
```

## 📱 Export Options

### PDF Export
To export as PDF for sharing:
1. Run the presentation
2. Use browser's Print function (Ctrl+P)
3. Select "Save as PDF"
4. Adjust margins and layout as needed

### Sharing
You can deploy to Streamlit Cloud for online access:
```bash
streamlit deploy
```

## 💡 Tips for Presenting

1. **Full Screen Mode**: Press F11 in your browser
2. **Use the Sidebar**: Easy navigation between slides
3. **Practice Transitions**: Know your flow between sections
4. **Interactive Demo**: Show the actual product if available
5. **Q&A Ready**: Have backup slides prepared

## 📞 Support

For questions or issues, contact: your.email@combridge.ai

---

**Communication Bridge AI** - Breaking Communication Barriers Through AI-Powered Sign Language Recognition
