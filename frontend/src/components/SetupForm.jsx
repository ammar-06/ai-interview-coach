import { useState } from 'react'

export default function SetupForm({ onStart }) {
  const [form, setForm] = useState({
    job_title: '',
    seniority: 'mid-level',
    key_skills: '',
    job_description: ''
  })

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value })
  }

  const handleSubmit = (e) => {
    e.preventDefault()

    onStart({
      ...form,
      key_skills: form.key_skills
        .split(',')
        .map((s) => s.trim())
        .filter(Boolean)
    })
  }

  return (
    <form className="card form" onSubmit={handleSubmit}>
      <input
        name="job_title"
        placeholder="Job Title"
        onChange={handleChange}
        required
      />

      <select name="seniority" onChange={handleChange}>
        <option>junior</option>
        <option>mid-level</option>
        <option>senior</option>
      </select>

      <input
        name="key_skills"
        placeholder="Skills (React, FastAPI, SQL)"
        onChange={handleChange}
      />

      <textarea
        name="job_description"
        placeholder="Paste job description"
        rows="7"
        onChange={handleChange}
        required
      />

      <button type="submit">Start Interview</button>
    </form>
  )
}