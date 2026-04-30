'use client'
import { useState } from 'react';

export default function Home() {
  const [risk, setRisk] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);
  const [formData, setFormData] = useState({
    prior_gpa: 3.0,
    attendance_pct: 75,
    quiz_avg: 60,
    assign_avg: 65,
    midterm: 55,
    study_hours_wk: 10,
    on_time_submit_pct: 80,
    lms_logins_wk: 5,
    forum_posts: 2,
    commute_min: 30,
    gender: "F",
    school_type: "Public",
    parent_edu: "Bachelors"
  });

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement>) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: ["gender", "school_type", "parent_edu"].includes(name) ? value : parseFloat(value)
    }));
  };

  async function score(e: React.FormEvent) {
    e.preventDefault();
    setLoading(true);
    try {
      const r = await fetch('http://localhost:8000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      if (r.ok) {
        setRisk(await r.json());
      } else {
        console.error("Failed to fetch prediction");
      }
    } catch (err) {
      console.error(err);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-900 text-slate-100 p-8 font-sans">
      <div className="max-w-6xl mx-auto">
        <header className="mb-10 text-center">
          <h1 className="text-4xl md:text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-r from-blue-400 to-emerald-400 mb-4">
            Student Performance & Risk Analytics
          </h1>
          <p className="text-slate-400 text-lg">Predict end-term outcomes and identify at-risk students instantly.</p>
        </header>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          <div className="lg:col-span-2 bg-slate-800 p-8 rounded-2xl shadow-xl border border-slate-700">
            <h2 className="text-2xl font-bold mb-6 border-b border-slate-700 pb-3">Student Profile Input</h2>
            <form onSubmit={score} className="grid grid-cols-1 md:grid-cols-2 gap-5">
              
              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Prior GPA (0-4.0)</label>
                <input type="number" step="0.1" name="prior_gpa" value={formData.prior_gpa} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>
              
              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Attendance %</label>
                <input type="number" name="attendance_pct" value={formData.attendance_pct} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Quiz Average %</label>
                <input type="number" name="quiz_avg" value={formData.quiz_avg} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Assignment Average %</label>
                <input type="number" name="assign_avg" value={formData.assign_avg} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Midterm Score %</label>
                <input type="number" name="midterm" value={formData.midterm} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Study Hours/Week</label>
                <input type="number" name="study_hours_wk" value={formData.study_hours_wk} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">On-Time Submission %</label>
                <input type="number" name="on_time_submit_pct" value={formData.on_time_submit_pct} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">LMS Logins/Week</label>
                <input type="number" name="lms_logins_wk" value={formData.lms_logins_wk} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>
              
              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Forum Posts</label>
                <input type="number" name="forum_posts" value={formData.forum_posts} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Commute Time (mins)</label>
                <input type="number" name="commute_min" value={formData.commute_min} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all" />
              </div>
              
              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">Gender</label>
                <select name="gender" value={formData.gender} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all">
                  <option value="M">Male</option>
                  <option value="F">Female</option>
                  <option value="Other">Other</option>
                </select>
              </div>

              <div className="space-y-1">
                <label className="text-sm font-medium text-slate-400">School Type</label>
                <select name="school_type" value={formData.school_type} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all">
                  <option value="Public">Public</option>
                  <option value="Private">Private</option>
                </select>
              </div>

              <div className="space-y-1 md:col-span-2">
                <label className="text-sm font-medium text-slate-400">Parent Education</label>
                <select name="parent_edu" value={formData.parent_edu} onChange={handleChange} className="w-full bg-slate-700/50 border border-slate-600 rounded-lg px-4 py-2.5 text-white focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all">
                  <option value="High School">High School</option>
                  <option value="Bachelors">Bachelors</option>
                  <option value="Masters">Masters</option>
                  <option value="PhD">PhD</option>
                </select>
              </div>

              <div className="col-span-1 md:col-span-2 mt-4">
                <button type="submit" disabled={loading} className="w-full py-3.5 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white font-bold rounded-lg shadow-[0_0_15px_rgba(59,130,246,0.5)] transform transition hover:-translate-y-0.5 disabled:opacity-50 disabled:transform-none">
                  {loading ? 'Analyzing Profile...' : 'Generate Risk Prediction'}
                </button>
              </div>
            </form>
          </div>

          <div className="bg-slate-800 p-8 rounded-2xl shadow-xl border border-slate-700 flex flex-col h-full">
            <h2 className="text-2xl font-bold mb-6 border-b border-slate-700 pb-3">Analysis Results</h2>
            
            {risk ? (
              <div className="flex-1 flex flex-col space-y-6 animate-in fade-in slide-in-from-bottom-4 duration-500">
                <div className="text-center p-8 bg-slate-900 rounded-2xl border border-slate-700 relative overflow-hidden">
                  <div className={`absolute inset-0 opacity-10 ${risk.at_risk ? 'bg-red-500' : 'bg-emerald-500'}`}></div>
                  <div className="text-slate-400 text-sm font-medium uppercase tracking-wider mb-3 relative z-10">Failure Risk Probability</div>
                  <div className={`text-7xl font-black relative z-10 ${risk.at_risk ? 'text-red-500' : 'text-emerald-500'}`}>
                    {(risk.risk_prob * 100).toFixed(1)}%
                  </div>
                  <div className={`mt-6 inline-flex px-6 py-2 rounded-full text-sm font-bold shadow-lg relative z-10 ${risk.at_risk ? 'bg-red-500/20 text-red-400 border border-red-500/30' : 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30'}`}>
                    {risk.at_risk ? '⚠️ AT RISK' : '✅ ON TRACK'}
                  </div>
                </div>

                <div className="bg-slate-900 rounded-2xl p-6 border border-slate-700 flex-1 relative overflow-hidden">
                   <div className="absolute top-0 left-0 w-1 h-full bg-blue-500"></div>
                  <h3 className="text-lg font-bold mb-4 flex items-center text-blue-400">
                    <span className="mr-2">💡</span> Suggested Interventions
                  </h3>
                  <ul className="space-y-4 text-sm text-slate-300">
                    {risk.at_risk ? (
                      <>
                        <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-red-500 mr-3 font-bold mt-0.5">•</span> <span>Mandatory advisor check-in within 48 hours to discuss academic standing.</span></li>
                        <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-red-500 mr-3 font-bold mt-0.5">•</span> <span>Provide structured spaced-repetition study guides for core subjects.</span></li>
                        <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-red-500 mr-3 font-bold mt-0.5">•</span> <span>Assign peer-tutor or study buddy for accountability.</span></li>
                        {formData.attendance_pct < 80 && <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-orange-400 mr-3 font-bold mt-0.5">•</span> <span>Implement automated absence alerts and attendance plan.</span></li>}
                      </>
                    ) : (
                      <>
                        <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-emerald-500 mr-3 font-bold mt-0.5">✓</span> <span>Student is performing well and on track to pass.</span></li>
                        <li className="flex items-start bg-slate-800/50 p-3 rounded-lg"><span className="text-emerald-500 mr-3 font-bold mt-0.5">✓</span> <span>Encourage participation in advanced projects or TA roles.</span></li>
                      </>
                    )}
                  </ul>
                </div>
              </div>
            ) : (
              <div className="flex-1 flex items-center justify-center text-slate-500 text-center p-8 bg-slate-900/50 rounded-2xl border border-dashed border-slate-700">
                <div>
                  <svg className="w-20 h-20 mx-auto mb-6 opacity-30 text-blue-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="1.5" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"></path></svg>
                  <p className="text-lg">Enter student details and click generate to see the risk prediction.</p>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}
