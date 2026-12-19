# Database Schema — Learning Management System (MySQL)

Database name: `auspify_lms`

- `UserProfile` (role: `admin`, `instructor`, `student`)
- `Course` (instructor FK, title, description, image, category, duration, level, status)
- `Lesson` (course FK, title, content, order, optional downloadable `material` file)
- `Enrollment` (student FK, course FK — unique together)
- `LessonProgress` (enrollment FK, lesson FK, completed boolean — unique together)
- `Assignment` (course FK, title, description, deadline, max_marks)
- `Submission` (assignment FK, student FK, file, marks, feedback, status — unique together)
- `Quiz` (course FK, title, description)
- `Question` (quiz FK, text, option_a..d, correct_option)
- `QuizAttempt` (quiz FK, student FK, score, total_questions, percentage, attempted_at)
