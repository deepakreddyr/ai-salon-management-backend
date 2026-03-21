-- =====================================================
-- EXTENSIONS
-- =====================================================

create extension if not exists "pgcrypto";
create extension if not exists "uuid-ossp";


-- =====================================================
-- ORGANIZATIONS (SALON BUSINESSES)
-- =====================================================

create table organizations (
    id uuid primary key default gen_random_uuid(),
    name text not null,
    owner_email text unique not null,
    phone text,
    subscription_plan text default 'starter',
    created_at timestamptz default now()
);


-- =====================================================
-- USERS (DASHBOARD USERS)
-- =====================================================

create table users (
    id uuid primary key references auth.users(id) on delete cascade,
    organization_id uuid references organizations(id) on delete cascade,
    name text,
    email text unique,
    role text default 'admin',
    created_at timestamptz default now()
);

create index idx_users_org on users(organization_id);


-- =====================================================
-- STORES (MULTI-LOCATION SUPPORT)
-- =====================================================

create table stores (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id) on delete cascade,
    name text not null,
    address text,
    city text,
    state text,
    country text,
    phone text,
    opening_time time,
    closing_time time,
    created_at timestamptz default now()
);

create index idx_stores_org on stores(organization_id);


-- =====================================================
-- STAFF
-- =====================================================

create table staff (
    id uuid primary key default gen_random_uuid(),
    store_id uuid references stores(id) on delete cascade,
    name text not null,
    role text,
    phone text,
    email text,
    is_active boolean default true,
    created_at timestamptz default now()
);

create index idx_staff_store on staff(store_id);


-- =====================================================
-- STAFF AVAILABILITY (IMPORTANT FOR BOOKING ENGINE)
-- =====================================================

create table staff_availability (
    id uuid primary key default gen_random_uuid(),
    staff_id uuid references staff(id) on delete cascade,
    weekday integer,
    start_time time,
    end_time time,
    created_at timestamptz default now()
);


-- =====================================================
-- SERVICES
-- =====================================================

create table services (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id) on delete cascade,
    name text not null,
    description text,
    duration_minutes integer,
    price numeric(10,2),
    created_at timestamptz default now()
);

create index idx_services_org on services(organization_id);


-- =====================================================
-- STORE SERVICES
-- =====================================================

create table store_services (
    id uuid primary key default gen_random_uuid(),
    store_id uuid references stores(id) on delete cascade,
    service_id uuid references services(id) on delete cascade,
    created_at timestamptz default now()
);


-- =====================================================
-- STAFF SERVICES
-- =====================================================

create table staff_services (
    id uuid primary key default gen_random_uuid(),
    staff_id uuid references staff(id) on delete cascade,
    service_id uuid references services(id) on delete cascade
);


-- =====================================================
-- CUSTOMERS (CRM)
-- =====================================================

create table customers (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id) on delete cascade,
    name text,
    phone text not null,
    email text,
    preferred_staff_id uuid references staff(id),
    total_visits integer default 0,
    total_spent numeric(10,2) default 0,
    created_at timestamptz default now()
);

create index idx_customers_phone on customers(phone);
create index idx_customers_org on customers(organization_id);


-- =====================================================
-- BOOKINGS
-- =====================================================

create table bookings (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id),
    store_id uuid references stores(id),
    customer_id uuid references customers(id),
    staff_id uuid references staff(id),
    service_id uuid references services(id),

    booking_time timestamptz not null,
    status text default 'confirmed',

    source text,
    notes text,

    created_at timestamptz default now()
);

create index idx_bookings_store_time
on bookings(store_id, booking_time);


-- =====================================================
-- CALL SESSIONS (AI CALL SESSION TRACKING)
-- =====================================================

create table call_sessions (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id),
    store_id uuid references stores(id),

    phone text,
    session_status text,
    started_at timestamptz default now(),
    ended_at timestamptz
);


-- =====================================================
-- CALL LOGS
-- =====================================================

create table call_logs (
    id uuid primary key default gen_random_uuid(),
    session_id uuid references call_sessions(id) on delete cascade,
    organization_id uuid references organizations(id),
    store_id uuid references stores(id),
    customer_id uuid references customers(id),

    phone text,
    call_duration integer,
    call_status text,

    provider_call_id text unique,
    call_cost numeric(10,2),
    overall_latency numeric(10,3),
    first_utterance_latency numeric(10,3),
    agent_id text,
    agent_name text,
    disconnection_reason text,

    booking_created boolean default false,
    booking_id uuid references bookings(id),
    recording_url text,

    created_at timestamptz default now()
);

create index idx_call_logs_store on call_logs(store_id);
create index idx_call_logs_provider_id on call_logs(provider_call_id);


-- =====================================================
-- CALL TRANSCRIPTS
-- =====================================================

create table call_transcripts (
    id uuid primary key default gen_random_uuid(),
    call_id uuid references call_logs(id) on delete cascade,

    transcript text,
    summary text,
    detected_intent text,

    classification text,
    callback_requested boolean default false,
    key_points jsonb,
    action_items jsonb,
    customer_name text,
    stylist_name text,
    service_requested text,
    appointment_time timestamptz,

    created_at timestamptz default now()
);


-- =====================================================
-- CONVERSATION MESSAGES (MESSAGE BY MESSAGE)
-- =====================================================

create table conversation_messages (
    id uuid primary key default gen_random_uuid(),
    session_id uuid references call_sessions(id) on delete cascade,

    role text,
    message text,

    created_at timestamptz default now()
);


-- =====================================================
-- NOTIFICATIONS
-- =====================================================

create table notifications (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id),
    customer_id uuid references customers(id),

    type text,
    channel text,

    message text,
    status text default 'pending',

    created_at timestamptz default now()
);


-- =====================================================
-- REVIEWS
-- =====================================================

create table reviews (
    id uuid primary key default gen_random_uuid(),
    booking_id uuid references bookings(id),
    customer_id uuid references customers(id),

    rating integer,
    comment text,

    created_at timestamptz default now()
);


-- =====================================================
-- ANALYTICS DAILY CACHE
-- =====================================================

create table analytics_daily (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id),
    store_id uuid references stores(id),

    date date,

    total_bookings integer,
    total_revenue numeric(10,2),
    total_calls integer,
    ai_bookings integer,
    missed_calls_recovered integer,

    created_at timestamptz default now()
);


-- =====================================================
-- AI INSIGHTS
-- =====================================================

create table ai_insights (
    id uuid primary key default gen_random_uuid(),
    organization_id uuid references organizations(id),

    insight_type text,
    insight_text text,
    frequency integer,

    created_at timestamptz default now()
);



CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS trigger AS $$
BEGIN
  INSERT INTO public.users (id, email, role, created_at)
  VALUES (
    NEW.id,
    NEW.email,
    'admin',
    NOW()
  )
  ON CONFLICT (id) DO NOTHING;
  RETURN NEW;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

DROP TRIGGER IF EXISTS on_auth_user_created ON auth.users;
CREATE TRIGGER on_auth_user_created
  AFTER INSERT ON auth.users
  FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();


INSERT INTO public.users (id, email, role, created_at)
SELECT id, email, 'admin', created_at
FROM auth.users
WHERE id NOT IN (SELECT id FROM public.users);