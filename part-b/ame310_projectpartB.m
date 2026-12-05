%% closed system piston-cylinder filled with air
% assumptions: ideal gas, constant specific heats, all gas molecules have
% same shape and mass, all collisions between molecules are elastic, no
% leakage, quasi-static piston motion, moving boundary, energy transfer
% permitted, continuum assumption, mass-less piston, linear process path
% problem 3.96 from textbook

%% constants
massA = 0; % mass of air, kg
massB = 0; % kg

%% adjustable parameters
fprintf('State 1 parameters \n')
initalP = "Enter side A P_1 (kPa): ";
AP_1 = input(initalP); % initial pressure, kPa
initialV = "Enter side A V_1 (m^3): ";
AV_1 = input(initialV); % initial volume, m^3
initialT = "Enter side A T_1 (K): ";
AT_1 = input(initialT); % initial temperature, K

initalP = "Enter side B P_1 (kPa): ";
BP_1 = input(initalP); 
initialV = "Enter side B V_1 (m^3): ";
BV_1 = input(initialV); 
initialT = "Enter side B T_1 (K): ";
BT_1 = input(initialT); 

%% solving for mass
if massA || massB == 0 
    massA = (AP_1*AV_1)/(0.287*AT_1);
    massB = (BP_1*BV_1)/(0.287*BT_1);
end

%% solving for final temperature + pressure
T_2 = (massA*AT_1 + massB*BT_1)/(massA + massB);
P_2 = ((massA+massB)*0.287*T_2)/(AV_1+BV_1);
AV_2 = (0.287*T_2*massA)/(P_2);
BV_2 = (0.287*T_2*massB)/(P_2);

%% printing outputs
fprintf('Mass A = %.2f kg\nMass B = %.2f kg\n', massA, massB)
fprintf('P_2 = %.2f kPa\nT_2 = %.2f K\n', P_2, T_2)

% pv diagrams for mass A and B
figure(1)
subplot(2, 1, 1)
plot(AV_1, AP_1, 'r*', 'LineWidth', 2)
hold on
grid on; grid minor;
plot(AV_2, P_2, 'b*', 'LineWidth', 2)
xlabel('Volume, m^3')
ylabel('Pressure, kPa')
title('P-V Diagram for Mass A')

x = linspace(AV_2, AV_1, 100);
y = ((P_2 - AP_1)/(AV_2 - AV_1))*x + 2200;
line(x, y, 'Color', 'k')
legend(["State 1", "State 2", "Process Path"])

subplot(2, 1, 2)
plot(BV_1, BP_1, 'r*', 'LineWidth', 2)
hold on
grid on; grid minor;
plot(BV_2, P_2, 'b*', 'LineWidth', 2)
xlabel('Volume, m^3')
ylabel('Pressure, kPa')
title('P-V Diagram for Mass B')

x = linspace(BV_2, BV_1, 100);
y = ((P_2 - BP_1)/(BV_2 - BV_1))*x + 3000;
line(x, y, 'Color', 'k', 'LineWidth', 1)
legend(["State 1", "State 2", "Process Path"])
