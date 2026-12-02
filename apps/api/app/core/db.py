from collections.abc import AsyncGenerator

from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncConnection, AsyncSession, async_sessionmaker, create_async_engine

from apps.api.app.models.base import Base
from apps.api.app.models import entities  # noqa: F401
from packages.shared.shared.config.settings import settings


engine = create_async_engine(settings.database_url, future=True, echo=False)
SessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as session:
        yield session


async def init_db() -> None:
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        await _run_compat_migrations(conn)


async def _run_compat_migrations(conn: AsyncConnection) -> None:
    await conn.run_sync(Base.metadata.create_all)
    dialect = conn.dialect.name
    if dialect == "sqlite":
        result = await conn.execute(text("PRAGMA table_info(auto_reply_rules)"))
        columns = {row[1] for row in result.fetchall()}
        if "parse_mode" not in columns:
            await conn.execute(
                text("ALTER TABLE auto_reply_rules ADD COLUMN parse_mode VARCHAR(16) NOT NULL DEFAULT 'plain'")
            )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "join_verify_fail_action", "VARCHAR(32) NOT NULL DEFAULT 'kick'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "join_verify_fail_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "join_verify_fail_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "join_verify_fail_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_delete_message", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_apply_to_mentions", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ad_block_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_enabled", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_allow_cost_sharing", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_allow_peer_recommendations", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_window_sec", "INTEGER NOT NULL DEFAULT 60"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_min_confidence", "INTEGER NOT NULL DEFAULT 60"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_min_action", "VARCHAR(32) NOT NULL DEFAULT 'warn'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_punish_mentioner", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_mentioner_warning_limit", "INTEGER NOT NULL DEFAULT 3"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_mentioner_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_mid_confidence", "INTEGER NOT NULL DEFAULT 75"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_mid_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_high_confidence", "INTEGER NOT NULL DEFAULT 90"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_ad_block_high_action", "VARCHAR(32) NOT NULL DEFAULT 'ban'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_delete_message", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_window_sec", "INTEGER NOT NULL DEFAULT 10"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_same_text_max", "INTEGER NOT NULL DEFAULT 3"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_different_text_max", "INTEGER NOT NULL DEFAULT 6"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "anti_spam_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_reply_delete_after_seconds", "INTEGER NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "group_configs", "ai_member_enabled", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "verification_challenges", "message_id", "INTEGER NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "keyword_rules", "delete_message", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "keyword_rules", "mute_user", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "keyword_rules", "ban_user", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "keyword_rules", "ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
        )
        await conn.execute(
            text(
                "UPDATE keyword_rules SET "
                "mute_user = CASE WHEN action = 'mute' THEN 1 ELSE mute_user END, "
                "ban_user = CASE WHEN action = 'ban' THEN 1 ELSE ban_user END, "
                "action = CASE WHEN action IN ('delete', 'mute', 'ban') THEN action ELSE 'delete' END"
            )
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "delete_message", "BOOLEAN NOT NULL DEFAULT 1"
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "mute_user", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "mute_minutes", "INTEGER NOT NULL DEFAULT 30"
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "ban_user", "BOOLEAN NOT NULL DEFAULT 0"
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
        )
        await _add_sqlite_column_if_missing(
            conn, "ad_keywords", "apply_to_mentions", "BOOLEAN NOT NULL DEFAULT 0"
        )
        return

    await _add_postgres_column_if_missing(
        conn, "auto_reply_rules", "parse_mode", "VARCHAR(16) NOT NULL DEFAULT 'plain'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "join_verify_fail_action", "VARCHAR(32) NOT NULL DEFAULT 'kick'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "join_verify_fail_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "join_verify_fail_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "join_verify_fail_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_delete_message", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_apply_to_mentions", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ad_block_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_enabled", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_allow_cost_sharing", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_allow_peer_recommendations", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_window_sec", "INTEGER NOT NULL DEFAULT 60"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_min_confidence", "INTEGER NOT NULL DEFAULT 60"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_min_action", "VARCHAR(32) NOT NULL DEFAULT 'warn'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_punish_mentioner", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_mentioner_warning_limit", "INTEGER NOT NULL DEFAULT 3"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_mentioner_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_mid_confidence", "INTEGER NOT NULL DEFAULT 75"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_mid_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_high_confidence", "INTEGER NOT NULL DEFAULT 90"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_ad_block_high_action", "VARCHAR(32) NOT NULL DEFAULT 'ban'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_action", "VARCHAR(32) NOT NULL DEFAULT 'mute'"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_delete_message", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_window_sec", "INTEGER NOT NULL DEFAULT 10"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_same_text_max", "INTEGER NOT NULL DEFAULT 3"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_different_text_max", "INTEGER NOT NULL DEFAULT 6"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_kick_minutes", "INTEGER NOT NULL DEFAULT 1"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_mute_minutes", "INTEGER NOT NULL DEFAULT 30"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "anti_spam_ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_reply_delete_after_seconds", "INTEGER NOT NULL DEFAULT 0"
    )
    await _add_postgres_column_if_missing(
        conn, "group_configs", "ai_member_enabled", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "verification_challenges", "message_id", "INTEGER NOT NULL DEFAULT 0"
    )
    await _add_postgres_column_if_missing(
        conn, "keyword_rules", "delete_message", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "keyword_rules", "mute_user", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "keyword_rules", "ban_user", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "keyword_rules", "ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
    )
    await conn.execute(
        text(
            "UPDATE keyword_rules SET "
            "mute_user = CASE WHEN action = 'mute' THEN TRUE ELSE mute_user END, "
            "ban_user = CASE WHEN action = 'ban' THEN TRUE ELSE ban_user END, "
            "action = CASE WHEN action IN ('delete', 'mute', 'ban') THEN action ELSE 'delete' END"
        )
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "delete_message", "BOOLEAN NOT NULL DEFAULT TRUE"
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "mute_user", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "mute_minutes", "INTEGER NOT NULL DEFAULT 30"
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "ban_user", "BOOLEAN NOT NULL DEFAULT FALSE"
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "ban_minutes", "INTEGER NOT NULL DEFAULT 1440"
    )
    await _add_postgres_column_if_missing(
        conn, "ad_keywords", "apply_to_mentions", "BOOLEAN NOT NULL DEFAULT FALSE"
    )


async def _add_sqlite_column_if_missing(
    conn: AsyncConnection, table_name: str, column_name: str, definition: str
) -> None:
    result = await conn.execute(text(f"PRAGMA table_info({table_name})"))
    columns = {row[1] for row in result.fetchall()}
    if column_name not in columns:
        await conn.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {definition}"))


async def _add_postgres_column_if_missing(
    conn: AsyncConnection, table_name: str, column_name: str, definition: str
) -> None:
    result = await conn.execute(
        text(
            "SELECT column_name FROM information_schema.columns "
            "WHERE table_name = :table_name AND column_name = :column_name"
        ),
        {"table_name": table_name, "column_name": column_name},
    )
    if result.first() is None:
        await conn.execute(text(f"ALTER TABLE {table_name} ADD COLUMN {column_name} {definition}"))
