"""Database tables for pre-MVP v3 (from docs/architecture/mock-db/, adapted so SQLite and Postgres both work).

Differences to the mock schema: arrays and JSONB become JSON columns; recipe nutrients and ingredients sit on
the recipe row (sample data, no Food.com yet); no rating table (the real recommender is SB-019 / SB-024).
Never stored by design: dish-scan photos and results, the text of safety-stop turns.
"""

from datetime import datetime, timezone

from sqlalchemy import (JSON, Boolean, Column, Date, DateTime, Float, ForeignKey, Integer, MetaData, String, Table, Text,
                        create_engine, event)
from sqlalchemy.engine import Engine

from src import config

md = MetaData()


def now() -> datetime:
    return datetime.now(timezone.utc)


persona = Table("persona", md,
    Column("id", Integer, primary_key=True), Column("name", String, nullable=False), Column("age", Integer),
    Column("city", String), Column("kind", String, nullable=False, default="demo"))

profile = Table("profile", md,
    Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE"), primary_key=True),
    Column("goals", String), Column("fitness_level", String), Column("injuries", String), Column("cuisine", String),
    Column("diet", String), Column("budget_eur_week", Integer), Column("max_cook_min", Integer),
    Column("conditions", String), Column("assumptions", JSON, default=list))

allergy = Table("allergy", md,
    Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE"), primary_key=True),
    Column("allergen", String, primary_key=True))

preference = Table("preference", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("kind", String, nullable=False), Column("item", String, nullable=False), Column("source", String, nullable=False),
    Column("created_at", DateTime(timezone=True), default=now))

recipe = Table("recipe", md,
    Column("id", Integer, primary_key=True), Column("name", String, nullable=False), Column("en", String),
    Column("cuisine", String), Column("slots", JSON), Column("diet_tags", JSON), Column("allergen_tags", JSON),
    Column("contains", JSON), Column("time_min", Integer),
    Column("kcal", Integer), Column("protein_g", Float), Column("fibre_g", Float), Column("carbs_g", Float),
    Column("fat_g", Float), Column("salt_g", Float), Column("sugar_g", Float), Column("veg_share", Float),
    Column("taste", Text), Column("ingredients", JSON))

workout = Table("workout", md,
    Column("id", Integer, primary_key=True), Column("name", String, nullable=False), Column("intensity", String),
    Column("minutes", Integer), Column("steps", JSON))

weekly_plan = Table("weekly_plan", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("week_start", Date, nullable=False), Column("recommender_version", String, nullable=False, default="improved"),
    Column("created_at", DateTime(timezone=True), default=now))

plan_item = Table("plan_item", md,
    Column("id", Integer, primary_key=True), Column("plan_id", Integer, ForeignKey("weekly_plan.id", ondelete="CASCADE")),
    Column("day", Date, nullable=False), Column("slot", String, nullable=False),
    Column("recipe_id", Integer, ForeignKey("recipe.id")), Column("workout_id", Integer, ForeignKey("workout.id")),
    Column("time", String), Column("match_score", Float), Column("why", Text), Column("citation", Text), Column("tag", String))

plan_change = Table("plan_change", md,
    Column("id", Integer, primary_key=True), Column("plan_id", Integer, ForeignKey("weekly_plan.id", ondelete="CASCADE")),
    Column("plan_item_id", Integer), Column("what", Text, nullable=False), Column("why", Text, nullable=False),
    Column("trigger", String, nullable=False), Column("citation", Text),
    Column("created_at", DateTime(timezone=True), default=now))

shopping_item = Table("shopping_item", md,
    Column("plan_id", Integer, ForeignKey("weekly_plan.id", ondelete="CASCADE"), primary_key=True),
    Column("item", String, primary_key=True), Column("qty", String), Column("grp", String),
    Column("checked", Boolean, default=False))

cycle_log = Table("cycle_log", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("day", Date, nullable=False), Column("period_start", Boolean, default=False), Column("flow", String),
    Column("end_day", Date))  # a period: day = first day, end_day = last day (empty while it is ongoing)

symptom_log = Table("symptom_log", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("day", Date, nullable=False), Column("symptom", String, nullable=False))

activity_log = Table("activity_log", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("day", Date, nullable=False), Column("type", String), Column("minutes", Integer), Column("feeling", String))

checkin = Table("checkin", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("week_start", Date), Column("energy", String), Column("cravings", String), Column("meals_followed", String))

chat_thread = Table("chat_thread", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("started_at", DateTime(timezone=True), default=now), Column("summary", Text),
    Column("expires_at", DateTime(timezone=True), nullable=False))

chat_message = Table("chat_message", md,
    Column("id", Integer, primary_key=True), Column("thread_id", Integer, ForeignKey("chat_thread.id", ondelete="CASCADE")),
    Column("role", String, nullable=False), Column("kind", String, default="text"), Column("title", String),
    Column("text", Text, nullable=False), Column("intent", String), Column("citations", JSON, default=list),
    Column("created_at", DateTime(timezone=True), default=now))

safety_event = Table("safety_event", md,
    Column("id", Integer, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("rule_id", String, nullable=False), Column("layer", String, nullable=False),
    Column("occurred_at", DateTime(timezone=True), default=now))

trace = Table("trace", md,
    Column("request_id", String, primary_key=True), Column("persona_id", Integer, ForeignKey("persona.id", ondelete="CASCADE")),
    Column("route", String), Column("chunk_ids", JSON, default=list), Column("chunk_scores", JSON, default=list),
    Column("ai_mode", String), Column("model", String), Column("prompt_version", String),
    Column("tool_calls", JSON, default=list), Column("checks", JSON, default=dict), Column("latency_ms", Integer),
    Column("created_at", DateTime(timezone=True), default=now))
# trace and safety_event have no message-text column on purpose (architecture: trust boundary B5).

_engine: Engine | None = None


def engine() -> Engine:
    global _engine
    if _engine is None:
        if config.DATABASE_URL.startswith("sqlite"):
            config.DATA_DIR.mkdir(parents=True, exist_ok=True)
            _engine = create_engine(config.DATABASE_URL, connect_args={"check_same_thread": False, "timeout": 15})

            @event.listens_for(_engine, "connect")
            def _fk_on(dbapi_conn, _):  # SQLite needs this for ON DELETE CASCADE
                cur = dbapi_conn.cursor()
                cur.execute("PRAGMA foreign_keys=ON")
                cur.execute("PRAGMA journal_mode=WAL")
                cur.close()
        else:
            _engine = create_engine(config.DATABASE_URL)
    return _engine


def create_all(reset: bool = False) -> None:
    if reset:
        md.drop_all(engine())
    md.create_all(engine())
    _add_missing_columns()


def _add_missing_columns() -> None:
    """Tiny migration for demo databases made before a column existed (no Alembic in the prototype)."""
    from sqlalchemy import inspect, text
    have = {c["name"] for c in inspect(engine()).get_columns("cycle_log")}
    if "end_day" not in have:
        with engine().begin() as c:
            c.execute(text("ALTER TABLE cycle_log ADD COLUMN end_day DATE"))
