-- 1. Top 10 artilheiros (sem gols contra)
SELECT atleta, COUNT(*) AS gols
FROM gols
WHERE tipo_de_gol <> 'Gol contra'
GROUP BY atleta
ORDER BY gols DESC
LIMIT 10;

-- 2. Gols por clube
SELECT clube, COUNT(*) AS total_gols
FROM gols
GROUP BY clube
ORDER BY total_gols DESC
LIMIT 10;

-- 3. Gols por faixa de minuto
SELECT faixa_minuto, COUNT(*) AS total
FROM gols
GROUP BY faixa_minuto
ORDER BY faixa_minuto;

-- 4. Quantidade de gols por tipo
SELECT tipo_de_gol, COUNT(*) AS total
FROM gols
GROUP BY tipo_de_gol
ORDER BY total DESC;

-- 5. Gols por tempo (1º contra 2º)
SELECT tempo, COUNT(*) AS total
FROM gols
GROUP BY tempo;