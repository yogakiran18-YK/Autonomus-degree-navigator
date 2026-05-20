import React, { useState, useEffect } from 'react';
import { BookOpen, TrendingUp, User, Target, Route, AlertTriangle } from 'lucide-react';

const API_BASE = 'http://127.0.0.1:8000';

function App() {
  const [loading, setLoading] = useState(true);
  const [data, setData] = useState({
    curriculum: null,
    marketTrends: null,
    profile: null,
    career: null,
    roadmap: null,
    skillGap: null
  });

  useEffect(() => {
    const fetchData = async () => {
      try {
        // Mock data to send to endpoints
        const syllabusText = "Intro to Computer Science. Topics include Python, Data Structures, Algorithms, Mathematics.";
        const jobDescriptions = ["Looking for ML Engineer with Python and PyTorch", "Data Scientist with NLP and Scikit-learn"];
        const studentData = [[3.8, 2, 85, 90]]; // GPA, Internships, Projects, NLP score
        const features = [3.8, 2, 85, 90];
        const currentSkills = ["Python", "Mathematics"];
        const targetSkill = "Generative AI";
        
        // Parallel API calls
        const [currRes, marketRes, profileRes, careerRes, roadmapRes, gapRes] = await Promise.all([
          fetch(`${API_BASE}/curriculum`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ syllabus_text: syllabusText })
          }),
          fetch(`${API_BASE}/market-trends`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ job_descriptions: jobDescriptions })
          }),
          fetch(`${API_BASE}/student-profile`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ student_data: studentData })
          }),
          fetch(`${API_BASE}/simulate-career`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ features })
          }),
          fetch(`${API_BASE}/generate-roadmap`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ current_skills: currentSkills, target_skill: targetSkill })
          }),
          fetch(`${API_BASE}/skill-gap`, {
            method: 'POST', headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ student_skills: currentSkills, market_skills: ["Python", "Machine Learning", "Generative AI"] })
          })
        ]);

        const currData = await currRes.json();
        const marketData = await marketRes.json();
        const profileData = await profileRes.json();
        const careerData = await careerRes.json();
        const roadmapData = await roadmapRes.json();
        const gapData = await gapRes.json();

        setData({
          curriculum: currData,
          marketTrends: marketData,
          profile: profileData,
          career: careerData,
          roadmap: roadmapData,
          skillGap: gapData
        });
      } catch (error) {
        console.error("Error fetching data:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) {
    return (
      <div className="loading-container" style={{ minHeight: '100vh' }}>
        <div className="loader"></div>
        <p>Agentic AI is analyzing your academic profile...</p>
      </div>
    );
  }

  return (
    <div className="app-container">
      <header className="header">
        <h1>Autonomous <span className="gradient-text">Degree Navigator</span></h1>
        <p>An Agentic AI Academic Strategist using LLM, ML, and NLP to dynamically guide your career trajectory.</p>
      </header>

      <div className="dashboard-grid">
        {/* Curriculum Agent */}
        <div className="glass-container animate-up delay-1">
          <div className="card-header">
            <BookOpen size={24} />
            <h2 className="card-title">Curriculum Agent</h2>
          </div>
          <p style={{ color: 'var(--text-secondary)', marginBottom: '16px', fontSize: '0.9rem' }}>
            NLP parsed course structure & dependencies.
          </p>
          <div style={{ marginBottom: '16px' }}>
            <h3 style={{ fontSize: '0.9rem', marginBottom: '8px', color: 'var(--text-secondary)' }}>Core Subjects</h3>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
              {data.curriculum?.subjects?.map(sub => (
                <span key={sub} className="badge badge-info">{sub}</span>
              ))}
            </div>
          </div>
          <div>
            <h3 style={{ fontSize: '0.9rem', marginBottom: '8px', color: 'var(--text-secondary)' }}>Key Topics</h3>
            {data.curriculum?.topics?.map(topic => (
              <div key={topic} className="list-item">
                <span>{topic}</span>
              </div>
            ))}
          </div>
        </div>

        {/* Market Trends Agent */}
        <div className="glass-container animate-up delay-2">
          <div className="card-header">
            <TrendingUp size={24} />
            <h2 className="card-title">Market Trends Agent</h2>
          </div>
          <p style={{ color: 'var(--text-secondary)', marginBottom: '16px', fontSize: '0.9rem' }}>
            Real-time industry skill demand via ML.
          </p>
          <div>
            {data.marketTrends?.trending_skills?.map((skill, idx) => (
              <div key={skill} className="list-item">
                <span style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                  <span style={{ color: 'var(--text-secondary)', fontSize: '0.8rem' }}>#{idx + 1}</span>
                  {skill}
                </span>
                <TrendingUp size={16} color="var(--text-secondary)" />
              </div>
            ))}
          </div>
        </div>

        {/* Student Profiling & Career Simulator */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
          <div className="glass-container animate-up delay-3">
            <div className="card-header">
              <User size={24} />
              <h2 className="card-title">Student Profile</h2>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <span style={{ color: 'var(--text-secondary)' }}>Assigned Cohort</span>
              <span className="badge badge-success">
                {data.profile?.clusters ? data.profile.clusters[data.profile.student_assignments?.[0]] : "Advanced"}
              </span>
            </div>
          </div>

          <div className="glass-container animate-up delay-3">
            <div className="card-header">
              <Target size={24} />
              <h2 className="card-title">Career Simulation</h2>
            </div>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '16px', fontSize: '0.9rem' }}>
              Predictive ML outcomes based on profile.
            </p>
            <div style={{ textAlign: 'center', margin: '24px 0' }}>
              <div style={{ fontSize: '3rem', fontWeight: 'bold', color: 'white', marginBottom: '8px' }}>
                {data.career?.employability_score}%
              </div>
              <div style={{ color: 'var(--text-secondary)' }}>Employability Score</div>
            </div>
            <div className="list-item" style={{ justifyContent: 'center', background: 'rgba(59, 130, 246, 0.1)', border: '1px solid rgba(59, 130, 246, 0.3)' }}>
              <strong style={{ color: '#3b82f6' }}>Predicted Role: {data.career?.predicted_role}</strong>
            </div>
          </div>
        </div>

        {/* Skill Gap & Planner Agent */}
        <div style={{ display: 'flex', flexDirection: 'column', gap: '24px' }}>
          <div className="glass-container animate-up delay-4">
            <div className="card-header">
              <AlertTriangle size={24} color="#f59e0b" />
              <h2 className="card-title">Skill Gap Analysis</h2>
            </div>
            <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginTop: '12px' }}>
              {data.skillGap?.missing_skills?.map(skill => (
                <span key={skill} className="badge badge-warning">{skill}</span>
              ))}
              {data.skillGap?.missing_skills?.length === 0 && (
                <span style={{ color: 'var(--text-secondary)' }}>No gaps detected for current target.</span>
              )}
            </div>
          </div>

          <div className="glass-container animate-up delay-4" style={{ flex: 1 }}>
            <div className="card-header">
              <Route size={24} />
              <h2 className="card-title">Planner Agent</h2>
            </div>
            <p style={{ color: 'var(--text-secondary)', marginBottom: '16px', fontSize: '0.9rem' }}>
              Adaptive academic roadmap to reach: <strong style={{ color: 'white' }}>{data.roadmap?.target}</strong>
            </p>
            <div style={{ position: 'relative', paddingLeft: '20px', borderLeft: '2px solid rgba(255,255,255,0.1)' }}>
              {data.roadmap?.roadmap?.map((step, idx) => (
                <div key={idx} style={{ position: 'relative', marginBottom: '16px' }}>
                  <div style={{ 
                    position: 'absolute', left: '-25px', top: '4px', 
                    width: '10px', height: '10px', borderRadius: '50%', 
                    background: '#3b82f6', border: '2px solid var(--bg-color)' 
                  }}></div>
                  <div style={{ fontWeight: '500' }}>{step}</div>
                  <div style={{ fontSize: '0.8rem', color: 'var(--text-secondary)', marginTop: '4px' }}>
                    Phase {idx + 1}
                  </div>
                </div>
              ))}
            </div>
            <div style={{ marginTop: '24px', textAlign: 'center' }}>
              <button className="btn-primary" style={{ width: '100%' }}>Optimize Next Semester</button>
            </div>
          </div>
        </div>

      </div>
    </div>
  );
}

export default App;