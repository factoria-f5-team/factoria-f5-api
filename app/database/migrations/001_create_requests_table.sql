
CREATE TABLE public.requests (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT NOT NULL,
    type TEXT NOT NULL CHECK (type IN ('poster', 'post', 'newsletter')),
    briefing TEXT NOT NULL CHECK (char_length(trim(briefing)) > 0),
    due_date DATE NOT NULL,
    requester_name TEXT NOT NULL,
    requester_email TEXT NOT NULL,
    image_url TEXT,
    image_public_id TEXT,
    status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending', 'accepted', 'not_completed', 'completed')),
    assignee_id BIGINT REFERENCES public.team_members(id) ON DELETE SET NULL,
    created_at DATE NOT NULL DEFAULT CURRENT_DATE
);
