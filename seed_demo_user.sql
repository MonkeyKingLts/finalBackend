-- 全量测试用户 demo / 密码 12345678
-- 执行前请确保表已创建: python -m src.app
-- 若尚无 bank_services，请先执行 seed_data.sql 前 16 行，或取消下面 bank_services 注释

PRAGMA foreign_keys = ON;

-- 若 bank_services 为空，可取消注释：
-- INSERT OR IGNORE INTO bank_services (id, service_name, service_type, description, contract_type, status, created_at, updated_at) VALUES
-- (1, 'Premium Checking', 'ACCOUNT', 'Checking account', 'LONG_TERM', 'AVAILABLE', datetime('now'), datetime('now')),
-- (2, 'Crypto Trading', 'INVESTMENT', 'Crypto', 'LONG_TERM', 'AVAILABLE', datetime('now'), datetime('now')),
-- (3, 'Business Loan Advisory', 'LOAN', 'Loan help', 'SHORT_TERM', 'AVAILABLE', datetime('now'), datetime('now'));

DELETE FROM transactions WHERE user_id = 100;
DELETE FROM consumption_stats WHERE user_id = 100;
DELETE FROM user_services WHERE user_id = 100;
DELETE FROM invoices WHERE user_id = 100;
DELETE FROM loans WHERE user_id = 100;
DELETE FROM investment_stats WHERE user_id = 100;
DELETE FROM investments WHERE user_id = 100;
DELETE FROM bank_cards WHERE user_id = 100;
DELETE FROM security_settings WHERE user_id = 100;
DELETE FROM system_settings WHERE user_id = 100;
DELETE FROM accounts WHERE user_id = 100;
DELETE FROM users WHERE id = 100;

INSERT INTO users (id, full_name, username, email, password_hash, birth_date, current_address, permanent_address, city, state, country, postal_code, avatar_url, status, created_at, updated_at) VALUES
(100, 'Demo Full', 'demo', 'demo@test.com', '$argon2id$v=19$m=65536,t=3,p=4$f+pQU8Ak83zXXWV/mYpftg$jMIz887OMQQws5bFHnmj7fAzfEWr9qjM9Vpk77HEttU', '1998-01-01', '1 Test Road', '1 Test Road', 'Beijing', 'BJ', 'China', '100000', NULL, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(100, 100, 'enc_4111111111111111', 'Demo Full', '2029-12-31', 'enc_101', 'ICBC', 'DEBIT', 5000.00, NULL, 'ACTIVE', datetime('now'), datetime('now')),
(101, 100, 'enc_4222222222222222', 'Demo Full', '2028-06-30', 'enc_202', 'ICBC', 'CREDIT', 800.00, 10000.00, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO accounts (id, user_id, total_balance, total_income, total_expense, total_saving, weekly_debit, weekly_credit, version, last_updated, created_at, updated_at) VALUES
(100, 100, 18000.00, 30000.00, 12000.00, 5000.00, 200.00, 800.00, 0, datetime('now'), datetime('now'), datetime('now'));

INSERT INTO system_settings (id, user_id, currency, timezone, notify_crypto, notify_merchant, notify_recommendation, created_at, updated_at) VALUES
(100, 100, 'CNY', '(GMT+08:00) Beijing', 1, 1, 1, datetime('now'), datetime('now'));

INSERT INTO security_settings (id, user_id, two_factor_enabled, last_password_change, login_attempts, lock_until, created_at, updated_at) VALUES
(100, 100, 0, datetime('now'), 0, NULL, datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(100, 100, 'Tech ETF', 'Technology', 12000.00, 10.50, '2024-01-15', 'HOLDING', datetime('now'), datetime('now')),
(101, 100, 'Bond Fund', 'Fixed Income', 5000.00, 3.20, '2023-06-01', 'HOLDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(100, 100, 'YEARLY', '2025', 17000.00, datetime('now'), datetime('now')),
(101, 100, 'MONTHLY', '2025-05', 1500.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(100, 100, 'PERSONAL', 8000.00, 5000.00, 24, 5.50, 350.00, '2025-03-01', '2027-03-01', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(100, 100, 'Shop A', 299.00, '2026-05-01 10:00:00', 'PAID', NULL, datetime('now'), datetime('now')),
(101, 100, 'Shop B', 1500.00, '2026-05-15 14:00:00', 'UNPAID', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(100, 100, 1, '2025-01-01 10:00:00', NULL, 'ACTIVE', datetime('now'), datetime('now')),
(101, 100, 2, '2025-06-01 10:00:00', '2027-06-01 10:00:00', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(100, 100, 'MONTHLY', '2025-05', NULL, 2800.00, NULL, datetime('now'), datetime('now')),
(101, 100, 'CATEGORY', '2025-05', 'Food', 600.00, 21.43, datetime('now'), datetime('now')),
(102, 100, 'WEEKLY', '2025-W20', NULL, 650.00, NULL, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(100, 'TXNDEMO001', 100, 100, 'Supermarket', 'SHOPPING', -120.50, 'CNY', 'COMPLETED', '2026-05-10 12:00:00', NULL, datetime('now'), datetime('now')),
(101, 'TXNDEMO002', 100, 100, 'Salary', 'DEPOSIT', 8000.00, 'CNY', 'COMPLETED', '2026-05-05 09:00:00', NULL, datetime('now'), datetime('now')),
(102, 'TXNDEMO003', 100, 101, 'Netflix', 'SERVICE', -15.00, 'CNY', 'COMPLETED', '2026-05-12 20:00:00', NULL, datetime('now'), datetime('now'));
