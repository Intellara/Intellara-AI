-- 1. Users (auth.users already exists; this table stores custom profile data)
create table if not exists public.users (
  id uuid primary key default gen_random_uuid(),
  auth_user_id uuid references auth.users(id) on delete cascade,
  email text unique not null,
  full_name text,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- 2. User profiles
create table if not exists public.user_profiles (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.users(id) on delete cascade,
  bio text,
  avatar_url text,
  country text,
  preferences jsonb default '{}'::jsonb,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- 3. Sessions
create table if not exists public.user_sessions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.users(id) on delete cascade,
  session_data jsonb default '{}'::jsonb,
  created_at timestamptz default now(),
  updated_at timestamptz default now()
);

-- 4. Chat interactions (used for logging)
create table if not exists public.chat_interactions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.users(id) on delete cascade,
  session_id text not null,
  user_message text not null,
  ai_response text not null,
  intent text,
  timestamp timestamptz default now()
);

-- 5. Courses catalog
create table if not exists public.courses (
  id text primary key,
  name text not null,
  description text,
  duration text,
  effort text,
  level text,
  topics text[],
  certificate_available boolean default true,
  start_dates text[],
  prerequisites text,
  created_at timestamptz default now()
);

-- seed baseline courses
insert into public.courses (id, name, description, duration, effort, level, topics, certificate_available, start_dates, prerequisites)
values
  ('intro-programming', 'Introduction to Programming', 'Learn Python fundamentals.', '4 weeks', '5-7 hrs/week', 'Beginner',
    array['Variables','Loops','Functions','Basic Data Structures'], true, array['2025-01-15','2025-02-15','2025-03-15'], 'Basic computer skills'),
  ('web-dev-fundamentals', 'Web Development Fundamentals', 'HTML, CSS, JS basics.', '6 weeks', '6-8 hrs/week', 'Beginner',
    array['HTML','CSS','JavaScript','Responsive Design'], true, array['2025-01-10','2025-02-10','2025-03-10'], 'Basic computer skills'),
  ('data-science-essentials', 'Data Science Essentials', 'Intro to data analysis.', '8 weeks', '7-10 hrs/week', 'Intermediate',
    array['Statistics','Data Analysis','Visualization','Python'], true, array['2025-01-20','2025-02-20','2025-03-20'], 'Basic programming knowledge')
on conflict (id) do nothing;

-- 6. Course enrollments (junction table)
create table if not exists public.course_enrollments (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.users(id) on delete cascade,
  course_id text references public.courses(id) on delete cascade,
  enrolled_at timestamptz default now(),
  progress numeric default 0 check (progress between 0 and 1),
  status text default 'in_progress'
);

-- 7. Certifications
create table if not exists public.certifications (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references public.users(id) on delete cascade,
  course_id text references public.courses(id) on delete cascade,
  issued_at timestamptz default now(),
  verification_code text unique not null,
  status text default 'issued'
);

-- index helpers
create index if not exists idx_chat_interactions_user on public.chat_interactions (user_id);
create index if not exists idx_course_enrollments_user on public.course_enrollments (user_id);
create index if not exists idx_certifications_user_course on public.certifications (user_id, course_id);