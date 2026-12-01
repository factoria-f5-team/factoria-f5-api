
CREATE TABLE public.requests (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),

    title TEXT NOT NULL,
    type TEXT NOT NULL,
    briefing TEXT NOT NULL,
    due_date DATE NOT NULL,

    requester_name TEXT NOT NULL,
    requester_email TEXT NOT NULL,

    image_url TEXT,
    image_public_id TEXT,

    status TEXT NOT NULL DEFAULT 'pending'
        CHECK (
            status IN (
                'pending',
                'accepted',
                'not_completed',
                'completed'
            )
        ),

    assignee_id UUID NULL,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
