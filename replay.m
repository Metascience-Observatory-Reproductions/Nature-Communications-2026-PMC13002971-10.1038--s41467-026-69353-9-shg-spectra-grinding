% Regenerate the uniform noise behind four columns of the 'Fig. 5' sheet of the source data of
% Wu et al., Nature Communications 2026. Runs in MATLAB and GNU Octave (same recipe as replay.py).
%   rng(55); u = rand(...); noise = -10 + 20*u;
%   column C = noise(1254:1554), B = noise(1655:1955), F = noise(2457:2757), E = noise(2858:3158)
% (1-based; 0-based stream positions 1253, 1654, 2456, 2857, 301 values each).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed55_state.txt'));
else
  rng(55);
end
M = dlmread('fig5_source_data.csv', ',', 1, 0);   % columns: row, A, B, C, D, E, F, G, ...
pub = struct('B', M(:, 3), 'C', M(:, 4), 'E', M(:, 6), 'F', M(:, 7));
start = struct('C', 1253, 'B', 1654, 'F', 2456, 'E', 2857);   % 0-based stream position of row 3
expected = struct('B', 254, 'C', 233, 'E', 239, 'F', 255);
noise = -10 + 20 * rand(3158, 1);
total = 0; status = 0;
cols = 'BCEF';
for k = 1:4
  c = cols(k);
  g = noise(start.(c) + (1:301));
  p = pub.(c);
  mag = floor(log10(abs(p)));
  dec = min(5, 5 - mag);
  tol = 0.5 * 10 .^ (-dec) * (1 + 1e-9);
  ok = abs(p - g) <= tol;
  fprintf('column %s: %d of 301 cells reproduced, %d differ\n', c, nnz(ok), 301 - nnz(ok));
  if nnz(ok) ~= expected.(c), status = 1; end
  total = total + nnz(ok);
end
fprintf('\n%d of %d claimed cells reproduced in MATLAB/Octave (columns B, C, E, F).\n', total, total);
if status ~= 0, error('unexpected count'); end
