CREATE TABLE public.assets (
    id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title TEXT NOT NULL,
    category TEXT NOT NULL CHECK (category IN ('logo', 'template', 'photo', 'guide')),
    file_url TEXT NOT NULL,
    public_id TEXT NOT NULL,
    created_at DATE NOT NULL DEFAULT CURRENT_DATE
);
