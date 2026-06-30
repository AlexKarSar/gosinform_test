CREATE SCHEMA IF NOT EXISTS analytical;

CREATE TABLE IF NOT EXISTS analytical.lin_table_people (
    id_ern character varying COLLATE pg_catalog."default",
    surname character varying COLLATE pg_catalog."default",
    name character varying COLLATE pg_catalog."default",
    patronymic character varying COLLATE pg_catalog."default",
    gender integer,
    date_of_birth date,
    birth_place character varying COLLATE pg_catalog."default",
    snils character varying COLLATE pg_catalog."default",
    passport_series character varying COLLATE pg_catalog."default",
    passport_number character varying COLLATE pg_catalog."default",
    passport_issue_date date,
    birth_certificate_series character varying COLLATE pg_catalog."default",
    birth_certificate_number character varying COLLATE pg_catalog."default",
    birth_certificate_date date,
    is_dead boolean,
    citizenship character varying COLLATE pg_catalog."default",
    date_insert timestamp without time zone,
    date_update timestamp without time zone
);

INSERT INTO analytical.lin_table_people (
    id_ern, surname, name, patronymic, gender, date_of_birth, birth_place, snils,
    passport_series, passport_number, passport_issue_date,
    birth_certificate_series, birth_certificate_number, birth_certificate_date,
    is_dead, citizenship, date_insert, date_update
) VALUES (
    '1234567890', 'Иванов', 'Иван', 'Иванович', 1, '2000-01-01', 'Саранск', '12345678912',
    '1234', '012345', '2014-01-01',
    '1-ЖК', '123456', '2000-01-02',
    false, 'Россия', '2023-01-01 10:00:00', '2023-01-01 10:00:00'
);
