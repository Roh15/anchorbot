## Initialize Everything (First Run)

From the project root:

```docker compose up -d```


This will automatically:

- Start PostgreSQL with pgvector

- Create the anchorbot database

- Run all SQL init scripts in db/init/

- Start pgAdmin

No manual SQL steps required.

## Access pgAdmin

- URL: http://localhost:5050

- Email: admin@anchorbot.com

- Password: admin

### Register PostgreSQL Server

#### General

`Name: Anchorbot Local`

#### Connection

- Host: postgres

- Port: 5432

- Database: anchorbot

- Username: anchorbot

- Password: anchorbot

- Save password: enabled

### Verify Database Setup

In pgAdmin → Query Tool:

```SELECT * FROM news_items LIMIT 5;```

```SELECT extname FROM pg_extension;```


You should see the vector extension enabled.

## Reinitialize Database (Schema + Data Reset)

⚠️ This deletes all data.

```
docker compose down -v
docker compose up -d
```

This will:

- Remove Postgres and pgAdmin volumes

- Recreate the database

- Re-run all SQL initialization scripts

## Restart Without Data Loss

```
docker compose down
docker compose up -d
```


Data and schemas remain intact.

## Notes

- SQL files in db/init/ run only on first database creation

- To change schemas or indexes, add a new numbered SQL file

- For destructive changes, reset volumes