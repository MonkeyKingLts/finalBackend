-- 示例数据：3 个用户 + 关联表
-- 使用前请先运行: python -m src.app  创建表结构
-- 执行: sqlite3 database.db < seed_data.sql

PRAGMA foreign_keys = ON;

-- ========== 全局数据（不依赖用户）==========
INSERT INTO trend_stocks (id, stock_name, price, return_rate, rank, created_at, updated_at) VALUES
(1, 'Tesla', 250.00, 5.25, 1, datetime('now'), datetime('now')),
(2, 'Apple', 195.50, 3.80, 2, datetime('now'), datetime('now')),
(3, 'NVIDIA', 880.00, 12.10, 3, datetime('now'), datetime('now'));

INSERT INTO bank_services (id, service_name, service_type, description, contract_type, status, created_at, updated_at) VALUES
(1, 'Premium Checking', 'ACCOUNT', 'High-yield checking with no monthly fee', 'LONG_TERM', 'AVAILABLE', datetime('now'), datetime('now')),
(2, 'Crypto Trading', 'INVESTMENT', 'Buy and sell major cryptocurrencies', 'LONG_TERM', 'AVAILABLE', datetime('now'), datetime('now')),
(3, 'Business Loan Advisory', 'LOAN', 'Consulting for commercial loan applications', 'SHORT_TERM', 'AVAILABLE', datetime('now'), datetime('now'));

-- ========== 用户 1: Alice ==========
INSERT INTO users (id, full_name, username, email, password_hash, birth_date, current_address, permanent_address, city, state, country, postal_code, avatar_url, status, created_at, updated_at) VALUES
(1, 'Alice Chen', 'alice', 'alice@example.com', '$2b$12$alice_hashed_password_placeholder', '1990-05-15', '123 Market St', '123 Market St', 'San Francisco', 'CA', 'USA', '94102', 'https://cdn.example.com/avatars/alice.png', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(1, 1, 'enc_card_4111111111111111', 'Alice Chen', '2028-12-31', 'enc_cvv_101', 'Chase', 'DEBIT', 8500.00, NULL, 'ACTIVE', datetime('now'), datetime('now')),
(2, 1, 'enc_card_4222222222222222', 'Alice Chen', '2027-06-30', 'enc_cvv_202', 'Chase', 'CREDIT', 1200.00, 15000.00, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO accounts (id, user_id, total_balance, total_income, total_expense, total_saving, weekly_debit, weekly_credit, version, last_updated, created_at, updated_at) VALUES
(1, 1, 25000.00, 45000.00, 20000.00, 8000.00, 350.00, 1200.00, 0, datetime('now'), datetime('now'), datetime('now'));

INSERT INTO system_settings (id, user_id, currency, timezone, notify_crypto, notify_merchant, notify_recommendation, created_at, updated_at) VALUES
(1, 1, 'USD', '(GMT-08:00) Pacific Time', 1, 0, 1, datetime('now'), datetime('now'));

INSERT INTO security_settings (id, user_id, two_factor_enabled, last_password_change, login_attempts, lock_until, created_at, updated_at) VALUES
(1, 1, 1, datetime('now'), 0, NULL, datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(1, 1, 'Tesla Stock', 'Electric Vehicles', 15000.00, 8.50, '2024-03-10', 'HOLDING', datetime('now'), datetime('now')),
(2, 1, 'Amazon E-commerce Fund', 'E-commerce', 8000.00, 5.20, '2023-11-01', 'HOLDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(1, 1, 'YEARLY', '2025', 23000.00, datetime('now'), datetime('now')),
(2, 1, 'MONTHLY', '2025-05', 2500.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(1, 1, 'PERSONAL', 10000.00, 6500.00, 36, 6.50, 305.50, '2025-01-01', '2028-01-01', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(1, 1, 'Acme Corp', 1250.00, '2026-05-20 14:30:00', 'SENT', 'https://cdn.example.com/invoices/inv-001.pdf', datetime('now'), datetime('now')),
(2, 1, 'CloudHost Inc', 89.99, '2026-05-28 09:00:00', 'PAID', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(1, 1, 1, '2025-06-01 10:00:00', NULL, 'ACTIVE', datetime('now'), datetime('now')),
(2, 1, 2, '2025-08-15 10:00:00', '2027-08-15 10:00:00', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(1, 1, 'MONTHLY', '2025-05', NULL, 3200.00, NULL, datetime('now'), datetime('now')),
(2, 1, 'CATEGORY', '2025-05', 'Entertainment', 450.00, 14.06, datetime('now'), datetime('now')),
(3, 1, 'CATEGORY', '2025-05', 'Bills', 1200.00, 37.50, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(1, 'TXN20260501001', 1, 1, 'Grocery Store', 'SHOPPING', -85.50, 'USD', 'COMPLETED', '2026-05-01 18:20:00', NULL, datetime('now'), datetime('now')),
(2, 'TXN20260502001', 1, 1, 'Salary Deposit', 'DEPOSIT', 5000.00, 'USD', 'COMPLETED', '2026-05-02 09:00:00', NULL, datetime('now'), datetime('now')),
(3, 'TXN20260515001', 1, 2, 'Online Subscription', 'SERVICE', -19.99, 'USD', 'COMPLETED', '2026-05-15 12:00:00', 'https://cdn.example.com/receipts/r-003.pdf', datetime('now'), datetime('now'));

-- ========== 用户 2: Bob ==========
INSERT INTO users (id, full_name, username, email, password_hash, birth_date, current_address, permanent_address, city, state, country, postal_code, avatar_url, status, created_at, updated_at) VALUES
(2, 'Bob Williams', 'bob', 'bob@example.com', '$2b$12$bob_hashed_password_placeholder', '1985-11-22', '456 Oak Ave', '789 Pine Rd', 'Austin', 'TX', 'USA', '73301', NULL, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(3, 2, 'enc_card_4333333333333333', 'Bob Williams', '2029-03-31', 'enc_cvv_303', 'Bank of America', 'DEBIT', 3200.00, NULL, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO accounts (id, user_id, total_balance, total_income, total_expense, total_saving, weekly_debit, weekly_credit, version, last_updated, created_at, updated_at) VALUES
(2, 2, 12000.00, 28000.00, 16000.00, 3500.00, 180.00, 0.00, 0, datetime('now'), datetime('now'), datetime('now'));

INSERT INTO system_settings (id, user_id, currency, timezone, notify_crypto, notify_merchant, notify_recommendation, created_at, updated_at) VALUES
(2, 2, 'USD', '(GMT-06:00) Central Time', 0, 1, 1, datetime('now'), datetime('now'));

INSERT INTO security_settings (id, user_id, two_factor_enabled, last_password_change, login_attempts, lock_until, created_at, updated_at) VALUES
(2, 2, 0, '2026-04-01 08:00:00', 1, NULL, datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(3, 2, 'Government Bond ETF', 'Fixed Income', 5000.00, 2.80, '2024-08-20', 'HOLDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(3, 2, 'YEARLY', '2025', 5000.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(2, 2, 'COMMERCIAL', 50000.00, 42000.00, 60, 7.25, 995.00, '2024-06-01', '2029-06-01', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(3, 2, 'Supplier XYZ', 4500.00, '2026-05-10 11:00:00', 'UNPAID', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(3, 2, 3, '2025-01-10 10:00:00', '2026-01-10 10:00:00', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(4, 2, 'WEEKLY', '2025-W20', NULL, 890.00, NULL, datetime('now'), datetime('now')),
(5, 2, 'CATEGORY', '2025-W20', 'Other', 320.00, 35.96, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(4, 'TXN20260510001', 2, 3, 'Office Supplies', 'SHOPPING', -156.00, 'USD', 'COMPLETED', '2026-05-10 15:45:00', NULL, datetime('now'), datetime('now')),
(5, 'TXN20260518001', 2, 3, 'Client Payment', 'TRANSFER_IN', 2800.00, 'USD', 'COMPLETED', '2026-05-18 10:30:00', NULL, datetime('now'), datetime('now'));

-- ========== 用户 3: Carol（冻结账户示例）==========
INSERT INTO users (id, full_name, username, email, password_hash, birth_date, current_address, permanent_address, city, state, country, postal_code, avatar_url, status, created_at, updated_at) VALUES
(3, 'Carol Martinez', 'carol', 'carol@example.com', '$2b$12$carol_hashed_password_placeholder', '1998-02-08', '88 Lake View', '88 Lake View', 'Seattle', 'WA', 'USA', '98101', NULL, 'FROZEN', datetime('now'), datetime('now'));

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(4, 3, 'enc_card_4444444444444444', 'Carol Martinez', '2026-01-31', 'enc_cvv_404', 'Wells Fargo', 'DEBIT', 150.00, NULL, 'FROZEN', datetime('now'), datetime('now'));

INSERT INTO accounts (id, user_id, total_balance, total_income, total_expense, total_saving, weekly_debit, weekly_credit, version, last_updated, created_at, updated_at) VALUES
(3, 3, 150.00, 5000.00, 4850.00, 0.00, 0.00, 0.00, 2, datetime('now'), datetime('now'), datetime('now'));

INSERT INTO system_settings (id, user_id, currency, timezone, notify_crypto, notify_merchant, notify_recommendation, created_at, updated_at) VALUES
(3, 3, 'USD', '(GMT-08:00) Pacific Time', 1, 1, 0, datetime('now'), datetime('now'));

INSERT INTO security_settings (id, user_id, two_factor_enabled, last_password_change, login_attempts, lock_until, created_at, updated_at) VALUES
(3, 3, 0, '2025-12-01 12:00:00', 5, '2026-06-02 12:00:00', datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(4, 3, 'Startup Seed Fund', 'Venture Capital', 2000.00, -15.00, '2025-06-01', 'PENDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(4, 3, 'MONTHLY', '2025-04', 0.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(3, 3, 'PERSONAL', 3000.00, 0.00, 12, 5.00, 256.00, '2024-01-01', '2025-01-01', 'PAID_OFF', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(4, 3, 'Freelance Client', 600.00, '2026-04-15 16:00:00', 'CANCELLED', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(4, 3, 2, '2024-12-01 10:00:00', '2025-12-01 10:00:00', 'EXPIRED', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(6, 3, 'MONTHLY', '2025-04', NULL, 980.00, NULL, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(6, 'TXN20260420001', 3, 4, 'ATM Withdrawal', 'WITHDRAWAL', -100.00, 'USD', 'COMPLETED', '2026-04-20 20:00:00', NULL, datetime('now'), datetime('now'));
