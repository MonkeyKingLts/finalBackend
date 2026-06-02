-- 为 test 用户 (user_id=5) 补全各表测试数据
-- 依赖：bank_services (id 1-3)、trend_stocks 已存在（全站共享，无需按用户插入）
PRAGMA foreign_keys = ON;

DELETE FROM transactions WHERE user_id = 5;
DELETE FROM consumption_stats WHERE user_id = 5;
DELETE FROM user_services WHERE user_id = 5;
DELETE FROM invoices WHERE user_id = 5;
DELETE FROM loans WHERE user_id = 5;
DELETE FROM investment_stats WHERE user_id = 5;
DELETE FROM investments WHERE user_id = 5;
DELETE FROM bank_cards WHERE user_id = 5;

UPDATE accounts SET
    total_balance = 15000.00,
    total_income = 25000.00,
    total_expense = 10000.00,
    total_saving = 4000.00,
    weekly_debit = 150.00,
    weekly_credit = 600.00,
    version = 0,
    last_updated = datetime('now'),
    updated_at = datetime('now')
WHERE user_id = 5;

UPDATE system_settings SET
    currency = 'CNY',
    timezone = '(GMT+08:00) Beijing',
    notify_crypto = 1,
    notify_merchant = 1,
    notify_recommendation = 0,
    updated_at = datetime('now')
WHERE user_id = 5;

UPDATE security_settings SET
    two_factor_enabled = 0,
    login_attempts = 0,
    lock_until = NULL,
    last_password_change = datetime('now'),
    updated_at = datetime('now')
WHERE user_id = 5;

INSERT INTO bank_cards (id, user_id, card_number, card_holder, expiry_date, cvv, bank_name, card_type, balance, credit_limit, status, created_at, updated_at) VALUES
(301, 5, 'enc_6111111111111111', 'Test User', '2029-10-31', 'enc_401', 'CCB', 'DEBIT', 4200.00, NULL, 'ACTIVE', datetime('now'), datetime('now')),
(302, 5, 'enc_6222222222222222', 'Test User', '2028-05-31', 'enc_402', 'CCB', 'CREDIT', 600.00, 8000.00, 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO investments (id, user_id, investment_name, category, investment_value, return_rate, investment_date, status, created_at, updated_at) VALUES
(301, 5, 'Test Stock Fund', 'Technology', 3000.00, 7.50, '2024-11-01', 'HOLDING', datetime('now'), datetime('now')),
(302, 5, 'Test Bond', 'Fixed Income', 2000.00, 2.50, '2025-01-10', 'HOLDING', datetime('now'), datetime('now'));

INSERT INTO investment_stats (id, user_id, stat_type, period, amount, created_at, updated_at) VALUES
(301, 5, 'YEARLY', '2025', 5000.00, datetime('now'), datetime('now')),
(302, 5, 'MONTHLY', '2025-05', 450.00, datetime('now'), datetime('now'));

INSERT INTO loans (id, user_id, loan_type, loan_amount, remaining_amount, loan_term_months, interest_rate, monthly_payment, start_date, end_date, status, created_at, updated_at) VALUES
(301, 5, 'PERSONAL', 5000.00, 3500.00, 12, 5.00, 430.00, '2025-06-01', '2026-06-01', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO invoices (id, user_id, counterparty, amount, issued_at, status, invoice_url, created_at, updated_at) VALUES
(301, 5, 'Test Shop', 99.00, '2026-05-10 12:00:00', 'PAID', NULL, datetime('now'), datetime('now')),
(302, 5, 'Test Vendor', 350.00, '2026-05-25 15:00:00', 'UNPAID', NULL, datetime('now'), datetime('now'));

INSERT INTO user_services (id, user_id, service_id, subscribed_at, expires_at, status, created_at, updated_at) VALUES
(301, 5, 1, '2025-05-01 10:00:00', NULL, 'ACTIVE', datetime('now'), datetime('now')),
(302, 5, 3, '2025-05-20 10:00:00', '2026-05-20 10:00:00', 'ACTIVE', datetime('now'), datetime('now'));

INSERT INTO consumption_stats (id, user_id, stat_type, period, category, amount, percentage, created_at, updated_at) VALUES
(301, 5, 'MONTHLY', '2025-05', NULL, 1800.00, NULL, datetime('now'), datetime('now')),
(302, 5, 'WEEKLY', '2025-W21', NULL, 420.00, NULL, datetime('now'), datetime('now')),
(303, 5, 'CATEGORY', '2025-05', 'Other', 300.00, 16.67, datetime('now'), datetime('now'));

INSERT INTO transactions (id, transaction_no, user_id, bank_card_id, description, type, amount, currency, status, transaction_time, receipt_url, created_at, updated_at) VALUES
(301, 'TXNTEST001', 5, 301, 'Test Grocery', 'SHOPPING', -88.00, 'CNY', 'COMPLETED', '2026-05-12 18:00:00', NULL, datetime('now'), datetime('now')),
(302, 'TXNTEST002', 5, 301, 'Test Salary', 'DEPOSIT', 6000.00, 'CNY', 'COMPLETED', '2026-05-05 09:00:00', NULL, datetime('now'), datetime('now')),
(303, 'TXNTEST003', 5, 302, 'Test Streaming', 'SERVICE', -29.00, 'CNY', 'COMPLETED', '2026-05-14 20:00:00', NULL, datetime('now'), datetime('now')),
(304, 'TXNTEST004', 5, 301, 'Transfer to Alice Chen (@alice)', 'TRANSFER_OUT', -500.00, 'CNY', 'COMPLETED', '2026-05-18 10:30:00', NULL, datetime('now'), datetime('now')),
(305, 'TXNTEST005', 5, 301, 'Transfer to Bob Williams (@bob)', 'TRANSFER_OUT', -1200.00, 'CNY', 'COMPLETED', '2026-05-20 14:15:00', NULL, datetime('now'), datetime('now')),
(306, 'TXNTEST006', 5, 301, 'Transfer to Demo User (@demo)', 'TRANSFER_OUT', -300.00, 'CNY', 'COMPLETED', '2026-05-22 09:45:00', NULL, datetime('now'), datetime('now')),
(307, 'TXNTEST007', 5, 302, 'Transfer to bankuser0526', 'TRANSFER_OUT', -800.00, 'CNY', 'COMPLETED', '2026-05-25 16:20:00', NULL, datetime('now'), datetime('now')),
(308, 'TXNTEST008', 5, 301, 'Transfer to Alice Zhang (@alice_test)', 'TRANSFER_OUT', -150.00, 'CNY', 'PENDING', '2026-06-01 11:00:00', NULL, datetime('now'), datetime('now')),
(309, 'TXNTEST009', 5, 301, 'Transfer from Alice Chen (@alice)', 'TRANSFER_IN', 200.00, 'CNY', 'COMPLETED', '2026-05-28 08:00:00', NULL, datetime('now'), datetime('now'));
