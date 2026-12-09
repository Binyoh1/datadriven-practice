CREATE TABLE fct_transactions (
    transaction_key BIGINT,
    transaction_id UUID,
    loan_key BIGINT,
    loan_installment_key BIGINT,
    amount DECIMAL,
    paid_on TIMESTAMP,
    transaction_status VARCHAR,
    transaction_type VARCHAR,
    PRIMARY KEY (transaction_key),
    UNIQUE (transaction_id)
);

CREATE TABLE fct_loans (
    loan_key BIGINT,
    loan_id UUID,
    customer_key BIGINT,
    loan_product_key INT,
    loan_amount DECIMAL,
    provided_on TIMESTAMP,
    maturity_date DATE,
    interest_rate DECIMAL,
    term_length INT,
    loan_status VARCHAR,
    PRIMARY KEY (loan_key),
    UNIQUE (loan_id)
);

CREATE TABLE dim_customers (
    customer_key BIGINT,
    customer_id UUID,
    customer_name VARCHAR,
    email VARCHAR,
    birth_date DATE,
    sex VARCHAR,
    registered_address VARCHAR,
    country VARCHAR,
    valid_from TIMESTAMP,
    valid_to TIMESTAMP,
    PRIMARY KEY (customer_key)
);

CREATE TABLE dim_loan_products (
    loan_product_key INT,
    loan_product VARCHAR,
    standard_interest_rate DECIMAL,
    standard_term_length INT,
    standard_term_unit VARCHAR,
    PRIMARY KEY (loan_product_key)
);

CREATE TABLE fct_loan_installments (
    installment_key BIGINT,
    installment_id UUID,
    loan_key BIGINT,
    installment_number INT,
    due_date DATE,
    principal_due DECIMAL,
    interest_due DECIMAL,
    total_amount_due DECIMAL,
    installment_status TEXT,  /* no type on the canvas */
    PRIMARY KEY (installment_key),
    UNIQUE (installment_id)
);

ALTER TABLE fct_loans
    ADD FOREIGN KEY (customer_key) REFERENCES dim_customers (customer_key);

ALTER TABLE fct_loans
    ADD FOREIGN KEY (loan_product_key) REFERENCES dim_loan_products (loan_product_key);

ALTER TABLE fct_loan_installments
    ADD FOREIGN KEY (loan_key) REFERENCES fct_loans (loan_key);

ALTER TABLE fct_transactions
    ADD FOREIGN KEY (loan_installment_key) REFERENCES fct_loan_installments (installment_key);

ALTER TABLE fct_transactions
    ADD FOREIGN KEY (loan_key) REFERENCES fct_loans (loan_key);
