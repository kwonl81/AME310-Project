%% closed system piston-cylinder filled with air
% assumptions: ideal gas, constant specific heats, all gas molecules have
% same shape and mass, all collisions between molecules are elastic, no
% leakage, quasi-static piston motion, moving boundary, energy transfer
% permitted, continuum assumption

%% constants
air_mass = 10; % mass of air, kg
p_area = 1; % piston area, m^2

%% adjustable parameters
initalP = "Enter P_1 (kPa): ";
P_1 = input(initalP); % initial pressure, kPa

initialV = "Enter V_1 (m^3): ";
V_1 = input(initialV); % initial volume, m^3

initialT = "Enter T_1 (K): ";
T_1 = input(initialT); % initial temperature, K

linearprocess = "Is this process linear? [Y/N] ";
yn = input(linearprocess, "s");

%% calculated properties
choose_pvt = "Select one to change (P, V, T): ";
var3 = input(choose_pvt, "s");
if strcmpi(var3, "P")
    enter_P = "Enter P_2: ";
    P_2 = input(enter_P); % kPa
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "V")
        enter_V = "Enter V_2: ";
        V_2 = input(enter_V); % m^3
        T_2 = (P_2*V_2)/(air_mass*0.287); % ideal gas equation, K
    elseif strcmpi(var4, "T")
        enter_T = "Enter T_2: ";
        T_2 = input(enter_T); % K
        V_2 = (P_1/P_2)*V_1; % ideal gas equation, m^3
    else
        V_2 = (P_1/P_2)*V_1; % ideal gas equation, m^3
        T_2 = (P_2*V_2)/(air_mass*0.287); % ideal gas equation, K
    end
elseif strcmpi(var3, "V")
    enter_V = "Enter V_2: ";
    V_2 = input(enter_V);
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "P")
        enter_P = "Enter P_2: ";
        P_2 = input(enter_P); 
        T_2 = (P_2*V_2)/(air_mass*0.287); 
    elseif strcmpi(var4, "T")
        enter_T = "Enter T_2: ";
        T_2 = input(enter_T);
        P_2 = (V_1/V_2)*P_1;
    else
        P_2 = (V_1/V_2)*P_1;
        T_2 = (P_2*V_2)/(air_mass*0.287);
    end
else 
    enter_T = "Enter T_2: ";
    T_2 = input(enter_T);
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "P")
        enter_P = "Enter P_2: ";
        P_2 = input(enter_P); 
        V_2 = T_2*(V_1/T_1);
    elseif strcmpi(var4, "V")
        enter_V = "Enter V_2: ";
        V_2 = input(enter_V);
        P_2 = T_2*(P_1/T_1);
    else
        P_2 = T_2*(P_1/T_1);
        V_2 = T_2*(V_1/T_1);
    end
end

cp = 1.004; % specific heat, kJ/kg*K
cv = 0.717; % specific heat, kJ/kg*K

if V_2-V_1 == 0
    Q = air_mass*cv*(T_2-T_1); % heat transfer, kJ
    W = 0; % work, kJ
    U = Q; % internal energy, kJ
elseif P_2-P_1 == 0
    Q = air_mass*cp*(T_2-T_1);
    W = P_1*(V_2-V_1);
    U = Q - W;
elseif P_1*V_1 == P_2*V_2 % when n = 1
    W = P_1*V_1*log(V_2/V_1);
    Q = W;
    U = 0;
else
    n = (log(P_1/P_2))/log(V_2/V_1);
    gamma = cp/cv;
    W = (P_2*V_2-P_1*V_1)/(1-n);
    Q = ((gamma-n)/(gamma-1))*W;
    U = air_mass*cv*(T_2-T_1);
end

%% printing properties
fprintf('Q = %.2f kJ\nW = %.2f kJ\nU = %.2f kJ\n', Q, W, U)
fprintf('P_2 = %.2f kPa\nV_2 = %.2f m^3\nT_2 = %.2f K\n', P_2, V_2, T_2)

% pv diagram
figure(1)
plot(V_1, P_1, 'r*', 'LineWidth', 2)
hold on
grid on; grid minor;
plot(V_2, P_2, 'b*', 'LineWidth', 2)


if strcmpi(yn, "Y")
    if V_2 > V_1
        x = linspace(V_1, V_2, 50);
        path = (P_2-P_1)/(V_2-V_1);
        yintercept = P_1 - path*V_1;
        plot(x, path*x + yintercept, 'k-', 'LineWidth', 1)
    elseif V_1 > V_2
        x = linspace(V_2, V_1, 50);
        path = (P_2-P_1)/(V_2-V_1);
        yintercept = P_1 - path*V_1;
        plot(x, path*x + yintercept, 'k-', 'LineWidth', 1)
    elseif V_1 == V_2 && P_1 < P_2
        plot([V_1 V_2], [P_1 P_2])
    elseif V_1 == V_2 && P_1 > P_2
        plot([V_1 V_2], [P_2 P_1])
    elseif P_1 == P_2 && V_1 < V_2
        plot([V_1 V_2], [P_1 P_2])
    elseif P_1 == P_2 && V_1 > V_2
        plot([V_2 V_1], [P_1 P_2])
    end
else
    fprintf(['Since the process path is NOT linear, there is no way to ' ...
        'determine what it looks like without further detail.\n'])
end

xlabel('Volume, m^3')
ylabel('Pressure, kPa')
title('P-V Diagram')
legend(["State 1", "State 2", "Process Path"])
