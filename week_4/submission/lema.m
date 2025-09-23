clear all;
close all;
rng(100);

% -------- Load scrambled image data ----------
fid = fopen('scrambled_lena.mat','r');
tline = fgetl(fid);
while tline(1)=='#'
    tline = fgetl(fid);
end
dims = sscanf(tline,'%d');
H = dims(1);
W = dims(2);
data = fscanf(fid,'%d');
fclose(fid);
img = reshape(data,H,W);

% -------- 4x4 tiles setup ----------------
tile_rows = 4;
tile_cols = 4;
tile_H = H / tile_rows;
tile_W = W / tile_cols;

tiles = {};
count = 1;
for r = 1:tile_H:H
    for c = 1:tile_W:W
        tiles{count} = double(img(r:r+tile_H-1, c:c+tile_W-1));
        count = count+1;
    end
end

N = length(tiles);       
s = randperm(N);         
sinit = s;

% Compute initial path cost
ds = path_cost_jigsaw(s, tiles, tile_rows, tile_cols);
best_s = s;
best_cost = ds;

% -------- Simulated Annealing parameters --------
Tm = 5e6;       % Initial temperature
T = Tm;
alpha = 0.9999; % Cooling rate
iter_max = 50000;

% --- For plotting convergence ---
cost_history = zeros(1,iter_max);
best_history = zeros(1,iter_max);
accept_prob_history = zeros(1,iter_max);

for i = 1:iter_max
    % --- single-tile swap neighbor ---
    id = randperm(N,2);
    snext = s;
    snext(id(1)) = s(id(2));
    snext(id(2)) = s(id(1));
    
    dsnext = path_cost_jigsaw(snext, tiles, tile_rows, tile_cols);
    delta = ds - dsnext;
    
    % --- Accept new state ---
    if delta > 0 || rand < exp(delta/T)
        s = snext;
        ds = dsnext;
    end
    
    % --- Update best solution ---
    if ds < best_cost
        best_cost = ds;
        best_s = s;
    end
    
    % Record stats
    cost_history(i) = ds;
    best_history(i) = best_cost;
    accept_prob_history(i) = exp(-delta/T); % Estimated acceptance probability
    
    % Cool down
    T = T * alpha;
end

% ---------------- FIGURE 1: Initial and Solved Puzzle ----------------
figure('Name','Puzzle Images','Position',[100 100 1000 500]);

% Initial Scrambled Puzzle
subplot(1,2,1);
recon = zeros(H,W);
count = 1;
for r = 1:tile_H:H
    for c = 1:tile_W:W
        recon(r:r+tile_H-1, c:c+tile_W-1) = tiles{sinit(count)};
        count = count+1;
    end
end
imshow(uint8(recon));
title('Initial Scrambled Puzzle','FontSize',12,'FontWeight','bold');

% Solved Puzzle
subplot(1,2,2);
recon = zeros(H,W);
count = 1;
for r = 1:tile_H:H
    for c = 1:tile_W:W
        recon(r:r+tile_H-1, c:c+tile_W-1) = tiles{best_s(count)};
        count = count+1;
    end
end
imshow(uint8(recon));
title('Solved Puzzle','FontSize',12,'FontWeight','bold');

% ---------------- FIGURE 2: Cost Convergence ----------------
figure('Name','Cost Convergence','Position',[200 200 800 500]);
plot(cost_history, 'b-', 'LineWidth',1); hold on;
plot(best_history, 'r-', 'LineWidth',1.5);
xlabel('Iteration','FontSize',11,'FontWeight','bold');
ylabel('Cost','FontSize',11,'FontWeight','bold');
title('Cost Convergence','FontSize',12,'FontWeight','bold');
legend('Current Cost','Best Cost','Location','northeast');
grid on;
set(gca,'FontSize',10);

% ---------------- FIGURE 3: Acceptance Probability ----------------
figure('Name','Acceptance Probability','Position',[300 300 800 500]);
plot(accept_prob_history,'m','LineWidth',1.5);
xlabel('Iteration','FontSize',11,'FontWeight','bold');
ylabel('Acceptance Probability','FontSize',11,'FontWeight','bold');
title('Estimated Acceptance Probability over Iterations','FontSize',12,'FontWeight','bold');
grid on;
set(gca,'FontSize',10);

% --- Flattened Final Image ---% ---------------- FIGURE 4: Flattened Final Image ----------------
figure('Name','Flattened Final Image','Position',[400 400 800 500]);
plot(recon(:), 'g^');
xlabel('Pixel Index','FontSize',11);
ylabel('Pixel Intensity','FontSize',11);
title('Final Image (Flattened)','FontSize',12);
grid on;

% ---------------- FIGURE 5: Energy and Probability ----------------
figure('Name','Energy and Acceptance Probability','Position',[500 500 900 600]);

% Energy (Cost) over Iterations
subplot(2,1,1);
plot(cost_history,'b-','LineWidth',1); hold on;
plot(best_history,'r-','LineWidth',1.5);
xlabel('Iteration','FontSize',11);
ylabel('Energy (Cost)','FontSize',11);
title('Energy (Cost) vs Iteration','FontSize',12);
legend('Current Energy','Best Energy','Location','northeast');
grid on;

% Acceptance Probability over Iterations
subplot(2,1,2);
plot(accept_prob_history,'m','LineWidth',1.5);
xlabel('Iteration','FontSize',11);
ylabel('Acceptance Probability','FontSize',11);
title('Acceptance Probability vs Iteration','FontSize',12);
grid on;
