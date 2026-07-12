-- cannot be ran within the named database session

drop database if exists riotgames;

create database riotgames;

-- reconnect to riotgames database before running the rest of the script

drop schema if exists data_product cascade;

create schema data_product;

create type data_product.tier_rank as enum (
	'IRON', 'BRONZE', 'SILVER', 'GOLD',
	'PLATINUM', 'EMERALD', 'DIAMOND',
	'MASTER', 'GRANDMASTER', 'CHALLENGER'
	);

create table data_product.tier_threshold( 
	tier data_product.tier_rank primary key,
	win_threshold int not null,
	avg_games_to_rank_up int
	generated always as (round(win_threshold / 0.55)) stored
);

create table data_product.league_player(
	player_id SERIAL primary key,
	puuid VARCHAR(100) unique not null,
	
	queue_type VARCHAR(50) not null 
		check (queue_type in ('RANKED_SOLO_5x5')),
	
	tier data_product.tier_rank references data_product.tier_threshold(tier),
	
	division VARCHAR(50)
		check (division in ('I','II','III','IV')),
	wins int default 0 
		check (wins >= 0),
	losses int default 0 
		check (losses >= 0),
		
	-- this column is resulting from an aggragation
	-- no INSERT or UPDATE, no manual entry
	-- 'stored' auto populates the column with the result of the aggregation

	games_played int generated always as (wins + losses) stored, 
	
	win_rate numeric generated always as (
		case when (wins + losses) = 0 then null 
				else round (wins::numeric / (wins + losses), 4) 
			end
		) stored,

	-- the (expression) references 
	-- another column on the same ROW
	-- casts 'wins' as a numeric data type
	-- round(numeric, integer) <-- a two-argument form 
	-- important to know because the (wins + losses) could result in an integer value
	-- the 4 specifies the # of decimal spaces to round up to
	-- required syntax; tells Postgres to calculate&&write as a real value
	-- when the expression changes, this says to recalculate&&overwrite
			
	game_name VARCHAR(100) not null,
	tag_line VARCHAR(100) not null,
	
	check(
			(tier is null and division is null)
			or
			(tier is not null and division is not null)
		 )
);

create table data_product.player_champions(
	player_id int not null references data_product.league_player(player_id),
	champion_id int not null,
	champion_name VARCHAR(50),
	champion_points int not null,
	champion_level int not null,
	primary key (player_id, champion_id) 
	-- these attributes BOTH need to be true
);

