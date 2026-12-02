CREATE TABLE IF NOT EXISTS courses (
    id          NUMBER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    code        VARCHAR2(20)  NOT NULL UNIQUE,
    title       VARCHAR2(200) NOT NULL,
    semester    NUMBER(2),
    description CLOB,
    embedding   VECTOR(384, FLOAT32)
)